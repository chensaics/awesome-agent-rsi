#!/usr/bin/env python3
"""元数据富化：从外部数据源补全论文/项目的被引数、venue、许可证、OA 状态、代码/数据关联。

策略:
  - 按 arxiv_id / doi / github_repo 批量查询 s2 / openalex / crossref / github API
  - 合并回 item 的 meta 字段，更新 license_name / license_class / venue / year
  - 自动建立 paper<->code (has_code) 和 paper<->dataset (has_dataset) 关系
  - 离线模式跳过网络查询

仅元数据；不下载全文。
"""
from __future__ import annotations

from common import get_logger, classify_license
from connectors import s2, openalex as oa, crossref as cr, github as gh
from state import StateStore

LOG = get_logger("rsi.enrich")


def enrich_item(item: dict, store: StateStore | None = None, offline: bool = False) -> dict:
    """对单条 item 进行元数据富化；返回更新后的 item（原地修改）。"""
    meta = item.get("meta", {}) or {}
    if isinstance(meta, str):
        import json
        try:
            meta = json.loads(meta)
        except Exception:  # noqa: BLE001
            meta = {}
    if offline:
        return item

    aid = item.get("arxiv_id", "")
    doi = item.get("doi", "")
    gh_repo = item.get("github_repo", "")
    enriched = False

    # --- S2 by arXiv / DOI ---
    if aid or doi:
        try:
            s2_data = None
            if aid:
                s2_data = s2.by_arxiv(aid)
            if not s2_data and doi:
                s2_data = s2.by_doi(doi)
            if s2_data:
                s2_meta = s2_data.get("meta", {})
                if not meta.get("citationCount"):
                    meta["citationCount"] = s2_meta.get("citationCount", 0)
                if not item.get("venue"):
                    item["venue"] = s2_data.get("venue", "")
                if not item.get("year"):
                    item["year"] = s2_data.get("year", "")
                if not item.get("doi") and s2_data.get("doi"):
                    item["doi"] = s2_data["doi"]
                # has_code / has_dataset signals
                if s2_meta.get("has_code"):
                    meta["has_code"] = True
                if s2_meta.get("has_dataset"):
                    meta["has_dataset"] = True
                if s2_meta.get("oa_pdf"):
                    meta["oa_pdf"] = s2_meta["oa_pdf"]
                if s2_meta.get("journal_name"):
                    meta["journal_name"] = s2_meta["journal_name"]
                enriched = True
        except Exception as e:  # noqa: BLE001
            LOG.debug("S2 enrich failed for %s: %s", item.get("id", ""), e)

    # --- OpenAlex by DOI ---
    if doi:
        try:
            oa_data = oa.by_doi(doi)
            if oa_data:
                oa_meta = oa_data.get("meta", {})
                if not item.get("venue"):
                    item["venue"] = oa_data.get("venue", "")
                if not meta.get("cited_by_count"):
                    meta["cited_by_count"] = oa_meta.get("cited_by_count", 0)
                if oa_meta.get("open_access"):
                    meta["open_access"] = True
                if not item.get("license_name") or item.get("license_name", "") in ("", "unknown"):
                    oa_lic = oa_data.get("license_name", "")
                    if oa_lic:
                        item["license_name"] = oa_lic
                        item["license_class"] = classify_license(oa_lic)
                if oa_meta.get("oa_url"):
                    meta["oa_url"] = oa_meta["oa_url"]
                if oa_meta.get("openalex_id"):
                    meta["openalex_id"] = oa_meta["openalex_id"]
                enriched = True
        except Exception as e:  # noqa: BLE001
            LOG.debug("OpenAlex enrich failed for %s: %s", item.get("id", ""), e)

    # --- Crossref by DOI ---
    if doi and not item.get("venue"):
        try:
            cr_data = cr.by_doi(doi)
            if cr_data:
                if not item.get("venue"):
                    item["venue"] = cr_data.get("venue", "")
                if not meta.get("is_referenced_by_count"):
                    cr_meta = cr_data.get("meta", {})
                    meta["is_referenced_by_count"] = cr_meta.get("is_referenced_by_count", 0)
                enriched = True
        except Exception as e:  # noqa: BLE001
            LOG.debug("Crossref enrich failed for %s: %s", item.get("id", ""), e)

    # --- GitHub by repo ---
    if gh_repo:
        try:
            gh_data = gh.repo_metadata(gh_repo)
            if gh_data:
                gh_meta = gh_data.get("meta", {})
                if not item.get("license_name") or item.get("license_name", "") in ("", "unknown"):
                    item["license_name"] = gh_data.get("license_name", "")
                    item["license_class"] = classify_license(gh_data.get("license_name"))
                if not meta.get("stars"):
                    meta["stars"] = gh_meta.get("stars", 0)
                if not meta.get("language"):
                    meta["language"] = gh_meta.get("language", "")
                if gh_meta.get("topics"):
                    meta["topics"] = gh_meta.get("topics", [])
                enriched = True
        except Exception as e:  # noqa: BLE001
            LOG.debug("GitHub enrich failed for %s: %s", item.get("id", ""), e)

    # --- LICENSE 文件内容匹配（licensee 式；API 许可证未知时回退）---
    if gh_repo and classify_license(item.get("license_name")) == "unknown":
        try:
            import license_match
            det = license_match.detect_repo_license(gh_repo)
            if det.get("spdx") and det.get("confidence", 0) >= 0.7:
                item["license_name"] = det["spdx"]
                item["license_class"] = classify_license(det["spdx"])
                meta["license_confidence"] = det["confidence"]
                meta["license_matched_via"] = det["matched_via"]
                enriched = True
        except Exception as e:  # noqa: BLE001
            LOG.debug("license content match failed for %s: %s", item.get("id", ""), e)

    # --- Auto-establish relationships ---
    if store and enriched:
        iid = item.get("id", "")
        if meta.get("has_code") and gh_repo:
            store.add_relationship(iid, f"gh:{gh_repo}", "has_code",
                                   evidence="s2_datasets")
        if meta.get("has_dataset") and meta.get("datasets"):
            for ds in meta.get("datasets", []):
                ds_url = ds.get("url", "")
                if ds_url:
                    store.add_relationship(iid, f"url:{ds_url}", "has_dataset",
                                           evidence=f"s2:dataset:{ds.get('name', '')}")

    item["meta"] = meta
    if enriched:
        item["license_class"] = classify_license(item.get("license_name"))
    return item


def enrich_batch(items: list[dict], store: StateStore | None = None,
                 offline: bool = False) -> list[dict]:
    """批量富化；返回更新的 items。"""
    enriched = 0
    for it in items:
        prev = dict(it)
        enrich_item(it, store, offline)
        if it != prev:
            enriched += 1
            if store:
                store.upsert_item(it, actor="pipeline:enrich")
    LOG.info("Enriched %d/%d items", enriched, len(items))
    return items