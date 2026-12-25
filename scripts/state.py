#!/usr/bin/env python3
"""持久化状态存储 + 状态机 + 审计日志（SQLite，单文件，开箱即用）。

状态机:
  discovered -> deduped -> classified -> summarized -> pending_review
             -> approved -> published
  任意状态 -> rejected / archived / failed
  failed -> discovered (重试, 带 retry_count 与 backoff)

表:
  items          主记录（论文/项目/数据集/基准），含规范化 ID、许可证、评分、状态
  item_versions  版本历史（arXiv v1/v2、repo commit/release）
  relationships  关联边（paper<->code, paper<->dataset, cites, fork_of, mirror_of）
  reviews        人工审核记录（reviewer, decision, reason, ts）
  events         全量审计事件（append-only，用于回溯）

所有写操作都追加 events，保证可回溯。
"""
from __future__ import annotations

import json
import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from common import DB_PATH, get_logger

LOG = get_logger("rsi.state")

STATES = [
    "discovered", "deduped", "classified", "enriched", "summarized",
    "pending_review", "approved", "published",
    "rejected", "archived", "failed",
]

# 合法转移
TRANSITIONS: dict[str, set[str]] = {
    "discovered": {"deduped", "rejected", "failed", "archived"},
    "deduped": {"classified", "rejected", "failed", "archived"},
    "classified": {"enriched", "summarized", "pending_review", "rejected", "failed", "archived"},
    "enriched": {"summarized", "rejected", "failed", "archived"},
    "summarized": {"pending_review", "rejected", "failed", "archived"},
    "pending_review": {"approved", "rejected", "archived", "failed"},
    "approved": {"published", "archived", "failed"},
    "published": {"archived"},
    "rejected": {"discovered", "archived"},   # 允许重新提交
    "archived": {"discovered"},               # 允许复活
    "failed": {"discovered", "archived"},     # 重试
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    id            TEXT PRIMARY KEY,          -- 规范化主键: arxiv:<id> / gh:<owner/repo> / doi:<...>
    kind          TEXT NOT NULL,             -- paper / project / dataset / benchmark / survey
    title         TEXT,
    url           TEXT,
    arxiv_id      TEXT,
    doi           TEXT,
    github_repo   TEXT,
    gitlab_repo   TEXT,
    hf_id         TEXT,
    year          TEXT,
    venue         TEXT,
    license_name  TEXT,
    license_class TEXT,
    relevance     REAL DEFAULT 0,
    quality       REAL DEFAULT 0,
    state         TEXT NOT NULL DEFAULT 'discovered',
    retry_count   INTEGER DEFAULT 0,
    next_retry_at REAL DEFAULT 0,
    tags          TEXT DEFAULT '[]',         -- JSON list
    chapter       TEXT,
    summary       TEXT,
    source        TEXT,                      -- 首次发现来源
    meta          TEXT DEFAULT '{}',         -- JSON 额外元数据
    created_at    REAL,
    updated_at    REAL
);
CREATE INDEX IF NOT EXISTS idx_items_state ON items(state);
CREATE INDEX IF NOT EXISTS idx_items_arxiv ON items(arxiv_id);
CREATE INDEX IF NOT EXISTS idx_items_github ON items(github_repo);

CREATE TABLE IF NOT EXISTS item_versions (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id    TEXT NOT NULL,
    version    TEXT,                          -- v2 / commit sha / release tag
    kind       TEXT,                          -- arxiv_version / commit / release
    url        TEXT,
    seen_at    REAL,
    meta       TEXT DEFAULT '{}',
    UNIQUE(item_id, version, kind)
);

CREATE TABLE IF NOT EXISTS relationships (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    src       TEXT NOT NULL,
    dst       TEXT NOT NULL,
    rel       TEXT NOT NULL,                  -- has_code / has_dataset / cites / fork_of / mirror_of / superseded_by
    evidence  TEXT,
    seen_at   REAL,
    UNIQUE(src, dst, rel)
);

CREATE TABLE IF NOT EXISTS reviews (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id   TEXT NOT NULL,
    reviewer  TEXT,
    decision  TEXT,                           -- approve / reject / defer
    reason    TEXT,
    ts        REAL
);

CREATE TABLE IF NOT EXISTS events (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ts       REAL,
    item_id  TEXT,
    actor    TEXT,                            -- pipeline / human:<name> / connector:<name>
    action   TEXT,
    detail   TEXT
);
CREATE INDEX IF NOT EXISTS idx_events_item ON events(item_id);
"""


def make_item_id(kind: str, *, arxiv: str = "", github: str = "",
                 gitlab: str = "", doi: str = "", hf: str = "", url: str = "") -> str:
    if arxiv:
        return f"arxiv:{arxiv}"
    if doi:
        return f"doi:{doi}"
    if github:
        return f"gh:{github}"
    if gitlab:
        return f"gl:{gitlab}"
    if hf:
        return f"hf:{hf}"
    return f"url:{url}"


class StateStore:
    def __init__(self, path: Path | None = None):
        self.path = Path(path) if path else DB_PATH
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.path))
        self._conn.row_factory = sqlite3.Row
        self._conn.executescript(SCHEMA)
        self._conn.commit()

    def close(self):
        self._conn.close()

    @staticmethod
    def _decode(row: sqlite3.Row | None) -> dict | None:
        if row is None:
            return None
        d = dict(row)
        for k in ("meta", "tags"):
            if isinstance(d.get(k), str):
                try:
                    d[k] = json.loads(d[k])
                except Exception:  # noqa: BLE001
                    d[k] = {} if k == "meta" else []
        return d

    @contextmanager
    def _tx(self) -> Iterator[sqlite3.Connection]:
        try:
            yield self._conn
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise

    # -- events / audit -----------------------------------------------------
    def log_event(self, item_id: str | None, actor: str, action: str, detail: str = ""):
        with self._tx() as c:
            c.execute(
                "INSERT INTO events(ts,item_id,actor,action,detail) VALUES(?,?,?,?,?)",
                (time.time(), item_id, actor, action, detail),
            )

    def events_for(self, item_id: str) -> list[dict]:
        rows = self._conn.execute(
            "SELECT * FROM events WHERE item_id=? ORDER BY ts", (item_id,)
        ).fetchall()
        return [dict(r) for r in rows]

    # -- items --------------------------------------------------------------
    def upsert_item(self, item: dict, actor: str = "pipeline") -> str:
        """插入或更新主记录；返回 item id。不改变 state（state 由 transition 管理）。"""
        iid = item.get("id") or make_item_id(
            item.get("kind", "paper"),
            arxiv=item.get("arxiv_id", ""), github=item.get("github_repo", ""),
            gitlab=item.get("gitlab_repo", ""), doi=item.get("doi", ""),
            hf=item.get("hf_id", ""), url=item.get("url", ""),
        )
        now = time.time()
        with self._tx() as c:
            existing = c.execute("SELECT id,state FROM items WHERE id=?", (iid,)).fetchone()
            if existing:
                c.execute(
                    """UPDATE items SET title=?,url=?,arxiv_id=?,doi=?,github_repo=?,
                       gitlab_repo=?,hf_id=?,year=?,venue=?,license_name=?,license_class=?,
                       relevance=?,quality=?,tags=?,chapter=?,summary=?,meta=?,updated_at=?
                       WHERE id=?""",
                    (item.get("title"), item.get("url"), item.get("arxiv_id"),
                     item.get("doi"), item.get("github_repo"), item.get("gitlab_repo"),
                     item.get("hf_id"), item.get("year"), item.get("venue"),
                     item.get("license_name"), item.get("license_class"),
                     item.get("relevance", 0), item.get("quality", 0),
                     json.dumps(item.get("tags", []), ensure_ascii=False),
                     item.get("chapter"), item.get("summary"),
                     json.dumps(item.get("meta", {}), ensure_ascii=False), now, iid),
                )
                self.log_event(iid, actor, "update", "")
            else:
                c.execute(
                    """INSERT INTO items(id,kind,title,url,arxiv_id,doi,github_repo,
                       gitlab_repo,hf_id,year,venue,license_name,license_class,relevance,
                       quality,state,tags,chapter,summary,source,meta,created_at,updated_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (iid, item.get("kind", "paper"), item.get("title"), item.get("url"),
                     item.get("arxiv_id"), item.get("doi"), item.get("github_repo"),
                     item.get("gitlab_repo"), item.get("hf_id"), item.get("year"),
                     item.get("venue"), item.get("license_name"), item.get("license_class"),
                     item.get("relevance", 0), item.get("quality", 0),
                     item.get("state", "discovered"),
                     json.dumps(item.get("tags", []), ensure_ascii=False),
                     item.get("chapter"), item.get("summary"), item.get("source"),
                     json.dumps(item.get("meta", {}), ensure_ascii=False), now, now),
                )
                self.log_event(iid, actor, "create", f"source={item.get('source')}")
        return iid

    def get_item(self, iid: str) -> dict | None:
        row = self._conn.execute("SELECT * FROM items WHERE id=?", (iid,)).fetchone()
        return self._decode(row)

    def find_by_arxiv(self, arxiv: str) -> dict | None:
        row = self._conn.execute(
            "SELECT * FROM items WHERE arxiv_id=?", (arxiv,)
        ).fetchone()
        return self._decode(row)

    def find_by_github(self, repo: str) -> dict | None:
        row = self._conn.execute(
            "SELECT * FROM items WHERE github_repo=?", (repo.lower(),)
        ).fetchone()
        return self._decode(row)

    def items_in_state(self, state: str, limit: int = 1000) -> list[dict]:
        rows = self._conn.execute(
            "SELECT * FROM items WHERE state=? ORDER BY relevance DESC, quality DESC LIMIT ?",
            (state, limit),
        ).fetchall()
        return [self._decode(r) for r in rows]

    def all_items(self) -> list[dict]:
        return [self._decode(r) for r in self._conn.execute("SELECT * FROM items").fetchall()]

    # -- state machine ------------------------------------------------------
    def transition(self, iid: str, to_state: str, actor: str = "pipeline",
                   reason: str = "") -> bool:
        if to_state not in STATES:
            raise ValueError(f"Unknown state: {to_state}")
        cur = self.get_item(iid)
        if cur is None:
            raise KeyError(iid)
        from_state = cur["state"]
        if to_state not in TRANSITIONS.get(from_state, set()):
            LOG.warning("Illegal transition %s: %s -> %s", iid, from_state, to_state)
            return False
        now = time.time()
        with self._tx() as c:
            if to_state == "failed":
                c.execute(
                    "UPDATE items SET state=?, retry_count=retry_count+1, "
                    "next_retry_at=?, updated_at=? WHERE id=?",
                    (to_state, now + min(3600 * (2 ** cur["retry_count"]), 86400), now, iid),
                )
            else:
                c.execute(
                    "UPDATE items SET state=?, updated_at=? WHERE id=?",
                    (to_state, now, iid),
                )
            self.log_event(iid, actor, f"transition:{from_state}->{to_state}", reason)
        return True

    def due_for_retry(self, now: float | None = None) -> list[dict]:
        now = now or time.time()
        rows = self._conn.execute(
            "SELECT * FROM items WHERE state='failed' AND next_retry_at<=?", (now,)
        ).fetchall()
        return [self._decode(r) for r in rows]

    # -- versions / relationships / reviews ---------------------------------
    def add_version(self, iid: str, version: str, kind: str, url: str = "", meta: dict | None = None):
        with self._tx() as c:
            c.execute(
                "INSERT OR IGNORE INTO item_versions(item_id,version,kind,url,seen_at,meta) "
                "VALUES(?,?,?,?,?,?)",
                (iid, version, kind, url, time.time(), json.dumps(meta or {}, ensure_ascii=False)),
            )
        self.log_event(iid, "pipeline", "version", f"{kind}:{version}")

    def add_relationship(self, src: str, dst: str, rel: str, evidence: str = ""):
        with self._tx() as c:
            c.execute(
                "INSERT OR IGNORE INTO relationships(src,dst,rel,evidence,seen_at) VALUES(?,?,?,?,?)",
                (src, dst, rel, evidence, time.time()),
            )
        self.log_event(src, "pipeline", "rel", f"{rel}->{dst}")

    def relationships_of(self, iid: str) -> list[dict]:
        rows = self._conn.execute(
            "SELECT * FROM relationships WHERE src=? OR dst=?", (iid, iid)
        ).fetchall()
        return [dict(r) for r in rows]

    def add_review(self, iid: str, reviewer: str, decision: str, reason: str = ""):
        with self._tx() as c:
            c.execute(
                "INSERT INTO reviews(item_id,reviewer,decision,reason,ts) VALUES(?,?,?,?,?)",
                (iid, reviewer, decision, reason, time.time()),
            )
        self.log_event(iid, f"human:{reviewer}", f"review:{decision}", reason)

    def counts_by_state(self) -> dict:
        rows = self._conn.execute(
            "SELECT state, COUNT(*) n FROM items GROUP BY state"
        ).fetchall()
        return {r["state"]: r["n"] for r in rows}