#!/usr/bin/env python3
"""Postgres 状态存储后端（可选，当 DATABASE_URL 环境变量设置时自动使用）。

与 SQLite StateStore 接口完全兼容，通过环境变量切换:
  - 不设置 DATABASE_URL → 继续使用 SQLite (data/state.db)
  - DATABASE_URL=postgresql://user:pass@host/db → 使用 Postgres

依赖: psycopg2 (可选，仅在启用 Postgres 时需要)
"""
from __future__ import annotations

import json
import os
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from common import DB_PATH, get_logger
from state import StateStore, SCHEMA as SQLITE_SCHEMA, make_item_id

LOG = get_logger("rsi.pg")

PG_URL = os.environ.get("DATABASE_URL", "")
PG_ENABLED = bool(PG_URL and PG_URL.startswith("postgres"))

# Postgres 兼容的 DDL（与 SQLite 类型适配）
PG_SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    id            TEXT PRIMARY KEY,
    kind          TEXT NOT NULL,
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
    relevance     DOUBLE PRECISION DEFAULT 0,
    quality       DOUBLE PRECISION DEFAULT 0,
    state         TEXT NOT NULL DEFAULT 'discovered',
    retry_count   INTEGER DEFAULT 0,
    next_retry_at DOUBLE PRECISION DEFAULT 0,
    tags          JSONB DEFAULT '[]',
    chapter       TEXT,
    summary       TEXT,
    source        TEXT,
    meta          JSONB DEFAULT '{}',
    created_at    DOUBLE PRECISION,
    updated_at    DOUBLE PRECISION
);
CREATE INDEX IF NOT EXISTS idx_items_state ON items(state);
CREATE INDEX IF NOT EXISTS idx_items_arxiv ON items(arxiv_id);
CREATE INDEX IF NOT EXISTS idx_items_github ON items(github_repo);

CREATE TABLE IF NOT EXISTS item_versions (
    id         SERIAL PRIMARY KEY,
    item_id    TEXT NOT NULL,
    version    TEXT,
    kind       TEXT,
    url        TEXT,
    seen_at    DOUBLE PRECISION,
    meta       JSONB DEFAULT '{}',
    UNIQUE(item_id, version, kind)
);

CREATE TABLE IF NOT EXISTS relationships (
    id        SERIAL PRIMARY KEY,
    src       TEXT NOT NULL,
    dst       TEXT NOT NULL,
    rel       TEXT NOT NULL,
    evidence  TEXT,
    seen_at   DOUBLE PRECISION,
    UNIQUE(src, dst, rel)
);

CREATE TABLE IF NOT EXISTS reviews (
    id        SERIAL PRIMARY KEY,
    item_id   TEXT NOT NULL,
    reviewer  TEXT,
    decision  TEXT,
    reason    TEXT,
    ts        DOUBLE PRECISION
);

CREATE TABLE IF NOT EXISTS events (
    id       SERIAL PRIMARY KEY,
    ts       DOUBLE PRECISION,
    item_id  TEXT,
    actor    TEXT,
    action   TEXT,
    detail   TEXT
);
CREATE INDEX IF NOT EXISTS idx_events_item ON events(item_id);
"""


class PostgresStore(StateStore):
    """Postgres 后端实现。与 StateStore 接口完全兼容。"""

    def __init__(self, dsn: str | None = None):
        self._dsn = dsn or PG_URL
        self._conn = None
        self.path = None  # no file path for PG
        try:
            import psycopg2
            self._conn = psycopg2.connect(self._dsn)
            self._conn.autocommit = False
        except ImportError:
            raise ImportError("psycopg2 required for Postgres backend. "
                            "Install with: pip install psycopg2-binary")
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Postgres: {e}")

        cur = self._conn.cursor()
        try:
            cur.execute(PG_SCHEMA)
            self._conn.commit()
        finally:
            cur.close()
        LOG.info("PostgresStore connected: %s", self._dsn.split("@")[-1])

    def close(self):
        if self._conn:
            self._conn.close()

    @staticmethod
    def _decode(row: tuple | None, columns: list[str]) -> dict | None:
        if row is None:
            return None
        d = dict(zip(columns, row))
        for k in ("meta", "tags"):
            if isinstance(d.get(k), str):
                try:
                    d[k] = json.loads(d[k])
                except Exception:
                    d[k] = {} if k == "meta" else []
        return d

    @contextmanager
    def _tx(self) -> Iterator:
        try:
            yield self._conn
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise

    def log_event(self, item_id: str | None, actor: str, action: str, detail: str = ""):
        with self._tx() as c:
            cur = c.cursor()
            cur.execute(
                "INSERT INTO events(ts,item_id,actor,action,detail) VALUES(%s,%s,%s,%s,%s)",
                (time.time(), item_id, actor, action, detail),
            )
            cur.close()

    def events_for(self, item_id: str) -> list[dict]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM events WHERE item_id=%s ORDER BY ts", (item_id,))
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
        cur.close()
        return [dict(zip(cols, r)) for r in rows]

    def upsert_item(self, item: dict, actor: str = "pipeline") -> str:
        iid = item.get("id") or make_item_id(
            item.get("kind", "paper"),
            arxiv=item.get("arxiv_id", ""), github=item.get("github_repo", ""),
            gitlab=item.get("gitlab_repo", ""), doi=item.get("doi", ""),
            hf=item.get("hf_id", ""), url=item.get("url", ""),
        )
        now = time.time()
        with self._tx() as c:
            cur = c.cursor()
            cur.execute("SELECT id,state FROM items WHERE id=%s", (iid,))
            exists = cur.fetchone()
            if exists:
                cur.execute(
                    """UPDATE items SET title=%s,url=%s,arxiv_id=%s,doi=%s,github_repo=%s,
                       gitlab_repo=%s,hf_id=%s,year=%s,venue=%s,license_name=%s,license_class=%s,
                       relevance=%s,quality=%s,tags=%s,chapter=%s,summary=%s,meta=%s,updated_at=%s
                       WHERE id=%s""",
                    (item.get("title"), item.get("url"), item.get("arxiv_id"),
                     item.get("doi"), item.get("github_repo"), item.get("gitlab_repo"),
                     item.get("hf_id"), item.get("year"), item.get("venue"),
                     item.get("license_name"), item.get("license_class"),
                     item.get("relevance", 0), item.get("quality", 0),
                     json.dumps(item.get("tags", [])),
                     item.get("chapter"), item.get("summary"),
                     json.dumps(item.get("meta", {})), now, iid),
                )
                self.log_event(iid, actor, "update", "")
            else:
                cur.execute(
                    """INSERT INTO items(id,kind,title,url,arxiv_id,doi,github_repo,
                       gitlab_repo,hf_id,year,venue,license_name,license_class,relevance,
                       quality,state,tags,chapter,summary,source,meta,created_at,updated_at)
                       VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (iid, item.get("kind", "paper"), item.get("title"), item.get("url"),
                     item.get("arxiv_id"), item.get("doi"), item.get("github_repo"),
                     item.get("gitlab_repo"), item.get("hf_id"), item.get("year"),
                     item.get("venue"), item.get("license_name"), item.get("license_class"),
                     item.get("relevance", 0), item.get("quality", 0),
                     item.get("state", "discovered"),
                     json.dumps(item.get("tags", [])),
                     item.get("chapter"), item.get("summary"), item.get("source"),
                     json.dumps(item.get("meta", {})), now, now),
                )
                self.log_event(iid, actor, "create", f"source={item.get('source')}")
            cur.close()
        return iid

    def get_item(self, iid: str) -> dict | None:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM items WHERE id=%s", (iid,))
        row = cur.fetchone()
        cols = [d[0] for d in cur.description]
        cur.close()
        return self._decode(row, cols) if row else None

    def find_by_arxiv(self, arxiv: str) -> dict | None:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM items WHERE arxiv_id=%s", (arxiv,))
        row = cur.fetchone()
        cols = [d[0] for d in cur.description]
        cur.close()
        return self._decode(row, cols) if row else None

    def find_by_github(self, repo: str) -> dict | None:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM items WHERE github_repo=%s", (repo.lower(),))
        row = cur.fetchone()
        cols = [d[0] for d in cur.description]
        cur.close()
        return self._decode(row, cols) if row else None

    def items_in_state(self, state: str, limit: int = 1000) -> list[dict]:
        cur = self._conn.cursor()
        cur.execute(
            "SELECT * FROM items WHERE state=%s ORDER BY relevance DESC, quality DESC LIMIT %s",
            (state, limit),
        )
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
        cur.close()
        return [self._decode(r, cols) for r in rows]

    def all_items(self) -> list[dict]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM items")
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
        cur.close()
        return [self._decode(r, cols) for r in rows]

    def transition(self, iid: str, to_state: str, actor: str = "pipeline",
                   reason: str = "") -> bool:
        from state import STATES, TRANSITIONS
        if to_state not in STATES:
            raise ValueError(f"Unknown state: {to_state}")
        cur_item = self.get_item(iid)
        if cur_item is None:
            raise KeyError(iid)
        from_state = cur_item["state"]
        if to_state not in TRANSITIONS.get(from_state, set()):
            LOG.warning("Illegal transition %s: %s -> %s", iid, from_state, to_state)
            return False
        now = time.time()
        with self._tx() as c:
            cur = c.cursor()
            if to_state == "failed":
                rc = cur_item.get("retry_count", 0) or 0
                cur.execute(
                    "UPDATE items SET state=%s, retry_count=retry_count+1, "
                    "next_retry_at=%s, updated_at=%s WHERE id=%s",
                    (to_state, now + min(3600 * (2 ** rc), 86400), now, iid),
                )
            else:
                cur.execute(
                    "UPDATE items SET state=%s, updated_at=%s WHERE id=%s",
                    (to_state, now, iid),
                )
            self.log_event(iid, actor, f"transition:{from_state}->{to_state}", reason)
            cur.close()
        return True

    def due_for_retry(self, now_val: float | None = None) -> list[dict]:
        now_val = now_val or time.time()
        cur = self._conn.cursor()
        cur.execute(
            "SELECT * FROM items WHERE state='failed' AND next_retry_at<=%s", (now_val,)
        )
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
        cur.close()
        return [self._decode(r, cols) for r in rows]

    def add_version(self, iid: str, version: str, kind: str, url: str = "",
                    meta: dict | None = None):
        with self._tx() as c:
            cur = c.cursor()
            cur.execute(
                "INSERT INTO item_versions(item_id,version,kind,url,seen_at,meta) "
                "VALUES(%s,%s,%s,%s,%s,%s) ON CONFLICT (item_id,version,kind) DO NOTHING",
                (iid, version, kind, url, time.time(),
                 json.dumps(meta or {})),
            )
            cur.close()
        self.log_event(iid, "pipeline", "version", f"{kind}:{version}")

    def add_relationship(self, src: str, dst: str, rel: str, evidence: str = ""):
        with self._tx() as c:
            cur = c.cursor()
            cur.execute(
                "INSERT INTO relationships(src,dst,rel,evidence,seen_at) "
                "VALUES(%s,%s,%s,%s,%s) ON CONFLICT (src,dst,rel) DO NOTHING",
                (src, dst, rel, evidence, time.time()),
            )
            cur.close()
        self.log_event(src, "pipeline", "rel", f"{rel}->{dst}")

    def relationships_of(self, iid: str) -> list[dict]:
        cur = self._conn.cursor()
        cur.execute("SELECT * FROM relationships WHERE src=%s OR dst=%s", (iid, iid))
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
        cur.close()
        return [dict(zip(cols, r)) for r in rows]

    def add_review(self, iid: str, reviewer: str, decision: str, reason: str = ""):
        with self._tx() as c:
            cur = c.cursor()
            cur.execute(
                "INSERT INTO reviews(item_id,reviewer,decision,reason,ts) VALUES(%s,%s,%s,%s,%s)",
                (iid, reviewer, decision, reason, time.time()),
            )
            cur.close()
        self.log_event(iid, f"human:{reviewer}", f"review:{decision}", reason)

    def counts_by_state(self) -> dict:
        cur = self._conn.cursor()
        cur.execute("SELECT state, COUNT(*) n FROM items GROUP BY state")
        rows = cur.fetchall()
        cur.close()
        return {r[0]: r[1] for r in rows}


def create_store() -> StateStore:
    """工厂函数：根据环境自动选择存储后端。"""
    if PG_ENABLED:
        try:
            return PostgresStore()
        except (ImportError, ConnectionError) as e:
            LOG.warning("Postgres unavailable (%s), falling back to SQLite", e)
    return StateStore()