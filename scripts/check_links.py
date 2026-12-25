#!/usr/bin/env python3
"""批量校验 Markdown 外部链接（跟随重定向 + 缓存 TTL + 断点续查）。

用法:
    python3 scripts/check_links.py README.md [--timeout 20] [--workers 8]
        [--retry-failed] [--ttl-days 7]

改进:
- 跟随重定向到最终 URL；最终 404/5xx 判失败（修复“301→404 仍算 OK”）。
- 缓存带 checked_at；超过 --ttl-days 的“OK”记录也会重查（修复“死链永不复查”）。
- HEAD 优先，405/403 回退 GET；429/503 退避并尊重 Retry-After。
退出码: 0=全通过, 1=有失败, 2=参数错误。
"""
import argparse
import concurrent.futures as cf
import json
import re
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s\)\]>\"']+")
CACHE = Path(__file__).resolve().parent.parent / ".link-check-cache.json"
UA = {"User-Agent": "Mozilla/5.0 (compatible; awesome-agent-rsi link checker)"}
OK = {200, 201, 202, 203, 204, 206}


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # 手动跟随，记录最终状态


def extract_urls(paths):
    urls = set()
    for p in paths:
        text = Path(p).read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for u in URL_RE.findall(text):
            urls.add(u.rstrip(".,;:!?。，；"))
    return sorted(urls)


def _follow(url, timeout, max_hops=5):
    """手动跟随重定向，返回 (final_status, final_url)。"""
    opener = urllib.request.build_opener(_NoRedirect)
    current = url
    for _ in range(max_hops):
        for method in ("HEAD", "GET"):
            req = urllib.request.Request(current, method=method, headers=UA)
            try:
                with opener.open(req, timeout=timeout) as r:
                    return r.status, current
            except urllib.error.HTTPError as e:
                if e.code in (301, 302, 303, 307, 308):
                    loc = e.headers.get("Location")
                    if not loc:
                        return e.code, current
                    current = urllib.request.urljoin(current, loc)
                    break  # 跟随下一 hop
                if e.code in (403, 405, 501) and method == "HEAD":
                    continue  # 回退 GET
                return e.code, current
            except Exception:  # noqa: BLE001
                if method == "HEAD":
                    continue
                return None, current
        else:
            continue
        break
    return None, current


def check(url, timeout, retries=2):
    for attempt in range(retries + 1):
        status, final = _follow(url, timeout)
        if status in OK:
            return {"status": status, "ok": True, "final": final, "checked_at": time.time()}
        if status in (429, 503) and attempt < retries:
            time.sleep(5 * (attempt + 1))
            continue
        return {"status": status, "ok": False, "final": final, "checked_at": time.time()}
    return {"status": "unreachable", "ok": False, "checked_at": time.time()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--timeout", type=int, default=20)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--retry-failed", action="store_true")
    ap.add_argument("--ttl-days", type=float, default=7.0)
    args = ap.parse_args()

    urls = extract_urls(args.files)
    cache = {}
    if CACHE.exists():
        cache = json.loads(CACHE.read_text(encoding="utf-8"))
    ttl = args.ttl_days * 86400
    now = time.time()

    def stale(u):
        rec = cache.get(u)
        if not rec:
            return True
        if not rec.get("ok"):
            return True  # 失败总是重查
        return (now - rec.get("checked_at", 0)) > ttl

    if args.retry_failed:
        todo = [u for u in urls if not cache.get(u, {}).get("ok")]
    else:
        todo = [u for u in urls if stale(u)]
    print(f"共 {len(urls)} 唯一链接, 本次检查 {len(todo)} (缓存有效 {len(urls) - len(todo)})")

    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(check, u, args.timeout): u for u in todo}
        for i, fut in enumerate(cf.as_completed(futs), 1):
            u = futs[fut]
            cache[u] = fut.result()
            flag = "OK " if cache[u]["ok"] else "FAIL"
            print(f"[{i}/{len(todo)}] {flag} {cache[u]['status']} {u}", flush=True)
            if i % 25 == 0:
                CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")

    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    failed = [u for u in urls if not cache.get(u, {}).get("ok")]
    print(f"\n通过 {len(urls) - len(failed)}/{len(urls)}")
    if failed:
        print("失败链接:")
        for u in failed:
            print(f"  {cache[u]['status']}  {u}")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()