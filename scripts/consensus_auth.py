#!/usr/bin/env python3
"""Consensus MCP OAuth 授权辅助。在不受限网络手动运行一次，获取 access_token。

用法:
    python scripts/consensus_auth.py [--port 8765] [--client-id X --client-secret Y]
        [--auth-endpoint URL --token-endpoint URL] [--no-browser]

流程: 连通性检测 → OAuth metadata 发现 → 动态客户端注册(RFC7591) →
PKCE 授权 URL（浏览器打开）→ 本地回调收 code → 换 token →
打印 GitHub secret 配置指引。token 只打印不落盘。

注意: 公司网络可能拦截 consensus.app；被拦截时请在个人电脑/手机热点等
不受限网络运行本脚本。
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import http.server
import json
import secrets
import sys
import threading
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://consensus.app"
RESOURCE = BASE + "/api-mcp/"  # RFC 8707 resource 参数（MCP 规范要求）
UA = {"User-Agent": "awesome-agent-rsi/2.0 (oauth-helper)"}


def _get_json(url: str, timeout: int = 10) -> dict | None:
    req = urllib.request.Request(url, headers={**UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8"))
            return data if isinstance(data, dict) else None
    except urllib.error.HTTPError:
        return None  # 4xx/5xx = 网络可达但该路径不存在
    except Exception:  # noqa: BLE001
        return None


def _post_json(url: str, payload: dict, timeout: int = 15) -> dict | None:
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={**UA, "Content-Type": "application/json", "Accept": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        print(f"  POST {url} → HTTP {e.code}: {body[:300]}", file=sys.stderr)
        return None
    except Exception as e:  # noqa: BLE001
        print(f"  POST {url} 失败: {e}", file=sys.stderr)
        return None


def _post_form(url: str, fields: dict, timeout: int = 15) -> dict | None:
    req = urllib.request.Request(
        url, data=urllib.parse.urlencode(fields).encode("utf-8"),
        headers={**UA, "Content-Type": "application/x-www-form-urlencoded",
                 "Accept": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        print(f"  token 交换失败 HTTP {e.code}: {body[:300]}", file=sys.stderr)
        return None
    except Exception as e:  # noqa: BLE001
        print(f"  token 交换失败: {e}", file=sys.stderr)
        return None


def check_connectivity() -> None:
    """网络层可达性检测（HTTP 4xx 也算可达）。被拦截时给出清晰指引并退出。"""
    url = BASE + "/.well-known/oauth-protected-resource"
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=8):
            return
    except urllib.error.HTTPError:
        return  # 可达
    except Exception as e:  # noqa: BLE001
        print(f"无法连接 consensus.app（{e}）。\n"
              "可能被公司网络安全策略拦截。请在不受限网络（个人电脑/手机热点）\n"
              "运行本脚本，或按公司流程为 consensus.app 申请加白。", file=sys.stderr)
        sys.exit(2)


def discover_metadata() -> dict:
    """按序尝试 well-known 路径，返回含 authorization_endpoint+token_endpoint 的 dict。

    失败返回 {}（供 connectors.consensus 刷新逻辑复用）。
    """
    candidates = [
        BASE + "/.well-known/oauth-authorization-server",
        BASE + "/.well-known/oauth-authorization-server/api-mcp",  # RFC8414 路径插入
    ]
    for url in candidates:
        meta = _get_json(url)
        if meta and meta.get("authorization_endpoint") and meta.get("token_endpoint"):
            return meta
    # protected-resource 元数据 → authorization_servers
    for url in (BASE + "/.well-known/oauth-protected-resource",
                BASE + "/.well-known/oauth-protected-resource/api-mcp"):
        pr = _get_json(url)
        for as_url in (pr or {}).get("authorization_servers", []) or []:
            as_url = as_url.rstrip("/")
            for meta_url in (as_url + "/.well-known/oauth-authorization-server",
                             as_url + "/.well-known/oauth-authorization-server/api-mcp"):
                meta = _get_json(meta_url)
                if meta and meta.get("authorization_endpoint") and meta.get("token_endpoint"):
                    return meta
    return {}


def register_client(meta: dict, redirect_uri: str) -> dict:
    """RFC7591 动态注册。优先 public client(none)，被拒回退 client_secret_post。"""
    reg = meta.get("registration_endpoint")
    if not reg:
        print("metadata 无 registration_endpoint，请用 --client-id 提供已有客户端。",
              file=sys.stderr)
        sys.exit(2)
    base_payload = {
        "client_name": "awesome-agent-rsi",
        "redirect_uris": [redirect_uri],
        "grant_types": ["authorization_code", "refresh_token"],
        "response_types": ["code"],
    }
    for auth_method in ("none", "client_secret_post"):
        client = _post_json(reg, {**base_payload, "token_endpoint_auth_method": auth_method})
        if client and client.get("client_id"):
            return client
    print("动态客户端注册失败。请用 --client-id/--client-secret 提供已有客户端。",
          file=sys.stderr)
    sys.exit(2)


def pkce_pair() -> tuple[str, str]:
    verifier = secrets.token_urlsafe(64)[:96]
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    return verifier, challenge


def wait_for_code(port: int, expected_state: str, timeout: int = 300) -> str:
    """本地监听 /callback，校验 state，返回授权 code。"""
    result: dict = {}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path != "/callback":
                self.send_response(404)
                self.end_headers()
                return
            qs = urllib.parse.parse_qs(parsed.query)
            self.send_response(200)
            self.end_headers()
            if qs.get("state", [""])[0] != expected_state:
                result["error"] = "state mismatch"
                self.wfile.write("state 校验失败，请重新运行脚本。".encode("utf-8"))
            elif "error" in qs:
                result["error"] = qs["error"][0]
                self.wfile.write(f"授权失败: {qs['error'][0]}，可关闭本页。".encode("utf-8"))
            else:
                result["code"] = qs.get("code", [""])[0]
                self.wfile.write("授权完成，可关闭本页返回终端。".encode("utf-8"))
            threading.Thread(target=self.server.shutdown, daemon=True).start()

        def log_message(self, *args):
            pass

    server = http.server.HTTPServer(("127.0.0.1", port), Handler)
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    print(f"等待授权回调（最多 {timeout}s，端口 {port}）…")
    t.join(timeout)
    server.shutdown()
    server.server_close()
    if result.get("error"):
        raise RuntimeError(f"授权失败: {result['error']}")
    if not result.get("code"):
        raise RuntimeError("等待授权回调超时，请重新运行脚本。")
    return result["code"]


def exchange_token(meta: dict, client: dict, code: str, verifier: str,
                   redirect_uri: str) -> dict:
    fields = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_uri,
        "client_id": client["client_id"],
        "code_verifier": verifier,
        "resource": RESOURCE,
    }
    if client.get("client_secret"):
        fields["client_secret"] = client["client_secret"]
    tok = _post_form(meta["token_endpoint"], fields)
    if not tok or not tok.get("access_token"):
        print("token 交换失败，请检查上方错误输出。", file=sys.stderr)
        sys.exit(2)
    return tok


def main():
    ap = argparse.ArgumentParser(description="Consensus MCP OAuth 授权辅助")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--client-id", default="")
    ap.add_argument("--client-secret", default="")
    ap.add_argument("--auth-endpoint", default="")
    ap.add_argument("--token-endpoint", default="")
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    check_connectivity()
    meta = discover_metadata()
    if args.auth_endpoint:
        meta["authorization_endpoint"] = args.auth_endpoint
    if args.token_endpoint:
        meta["token_endpoint"] = args.token_endpoint
    if not (meta.get("authorization_endpoint") and meta.get("token_endpoint")):
        print("OAuth metadata 发现失败。可用 --auth-endpoint/--token-endpoint 手动指定\n"
              "（从 Consensus 文档或管理员处获取）。", file=sys.stderr)
        sys.exit(2)

    redirect_uri = f"http://localhost:{args.port}/callback"
    if args.client_id:
        client = {"client_id": args.client_id, "client_secret": args.client_secret}
    else:
        client = register_client(meta, redirect_uri)

    verifier, challenge = pkce_pair()
    state = secrets.token_urlsafe(16)
    params = {
        "response_type": "code",
        "client_id": client["client_id"],
        "redirect_uri": redirect_uri,
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
        "resource": RESOURCE,
    }
    scopes = meta.get("scopes_supported")
    if scopes:
        params["scope"] = " ".join(scopes)
    auth_url = meta["authorization_endpoint"] + "?" + urllib.parse.urlencode(params)

    print("\n请在浏览器打开以下 URL 完成 Consensus 登录授权：\n")
    print(auth_url + "\n")
    if not args.no_browser:
        try:
            import webbrowser
            webbrowser.open(auth_url)
        except Exception:  # noqa: BLE001
            pass

    code = wait_for_code(args.port, state)
    tok = exchange_token(meta, client, code, verifier, redirect_uri)

    print("\n" + "=" * 64)
    print("授权成功！请按以下步骤配置 GitHub Actions：")
    print("=" * 64)
    print(f"\naccess_token（expires_in={tok.get('expires_in', '?')}s）:\n{tok['access_token']}")
    if tok.get("refresh_token"):
        print(f"\nrefresh_token:\n{tok['refresh_token']}")
    print("\n1. GitHub 仓库 → Settings → Secrets and variables → Actions → New repository secret:")
    print("   CONSENSUS_ACCESS_TOKEN = <上面的 access_token>")
    if tok.get("refresh_token"):
        print("2. 可选（token 过期时 CI 自动刷新一次）:")
        print("   CONSENSUS_REFRESH_TOKEN = <refresh_token>")
        print(f"   CONSENSUS_CLIENT_ID = {client['client_id']}")
        if client.get("client_secret"):
            print("   CONSENSUS_CLIENT_SECRET = <注册返回的 client_secret>")
        print(f"   CONSENSUS_TOKEN_ENDPOINT = {meta['token_endpoint']}")
        print("   注意: refresh token 若轮换，CI 无法回写 secret，长期过期需重跑本脚本。")
    print("3. 本地冒烟验证:")
    print("   export CONSENSUS_ACCESS_TOKEN=<access_token>")
    print("   PYTHONPATH=scripts python -c \"from connectors import consensus; "
          "print(consensus.search('LLM agent self-improvement', page_size=3))\"")
    print("4. GitHub Actions 手动触发 Watch Repos & Pipeline（stage=discover）验证召回。")


if __name__ == "__main__":
    main()
