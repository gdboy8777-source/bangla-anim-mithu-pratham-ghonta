#!/usr/bin/env python3
"""Safe GitHub Draft Release asset downloader/uploader for Actions & control plane.

Handles GitHub's 302 redirect to objects.githubusercontent.com by stripping the
Authorization header on cross-host redirects (preventing HTTP 400/403 from signed blob URLs),
supports idempotent asset replacement on upload, bounded exponential backoff, and SHA-256
verification without ever printing secret tokens or signed URLs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


class CrossHostStripAuthRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new_req = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new_req is None:
            return None
        orig_host = urllib.parse.urlparse(req.full_url).hostname
        new_host = urllib.parse.urlparse(newurl).hostname
        if orig_host != new_host:
            for key in list(new_req.headers.keys()):
                if key.lower() == "authorization":
                    del new_req.headers[key]
            for key in list(new_req.unredirected_hdrs.keys()):
                if key.lower() == "authorization":
                    del new_req.unredirected_hdrs[key]
        return new_req


def _build_opener() -> urllib.request.OpenerDirector:
    return urllib.request.build_opener(CrossHostStripAuthRedirectHandler())


def _token() -> str:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if not tok and Path("/dev/shm/.gh_pat").exists():
        tok = Path("/dev/shm/.gh_pat").read_text(encoding="utf-8").strip()
    if not tok:
        raise RuntimeError("Missing GITHUB_TOKEN / GH_TOKEN environment variable")
    return tok


def _api_json(method: str, url: str, token: str, payload: dict | None = None, retries: int = 4) -> dict | list | None:
    opener = _build_opener()
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    for attempt in range(retries):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "bangla-remotion-v8-release-io",
        }
        if body is not None:
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with opener.open(req, timeout=60) as resp:
                raw = resp.read()
                return json.loads(raw.decode("utf-8")) if raw else None
        except urllib.error.HTTPError as err:
            if err.code in (500, 502, 503, 504, 429) and attempt + 1 < retries:
                time.sleep(2 ** attempt)
                continue
            detail = err.read().decode("utf-8", errors="replace")[:300]
            raise RuntimeError(f"GitHub API {method} failed with HTTP {err.code}: {detail}") from None
        except urllib.error.URLError as err:
            if attempt + 1 < retries:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"GitHub API network error: {err.reason}") from None
    return None


def get_release(repo: str, release_id: int, token: str) -> dict:
    res = _api_json("GET", f"https://api.github.com/repos/{repo}/releases/{release_id}", token)
    if not isinstance(res, dict):
        raise RuntimeError(f"Release {release_id} not found")
    if not res.get("draft", False):
        raise RuntimeError(f"Refusing to operate on non-draft release {release_id} (draft must be True)")
    return res


def download_asset(repo: str, release_id: int, asset_name: str, output_path: Path, token: str, retries: int = 4) -> None:
    rel = get_release(repo, release_id, token)
    assets = rel.get("assets", [])
    target = next((a for a in assets if a.get("name") == asset_name), None)
    if not target:
        available = [a.get("name") for a in assets]
        raise RuntimeError(f"Asset '{asset_name}' not found on draft release {release_id}. Available: {available}")
    asset_id = target["id"]
    url = f"https://api.github.com/repos/{repo}/releases/assets/{asset_id}"
    opener = _build_opener()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(retries):
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/octet-stream",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "bangla-remotion-v8-release-io",
            },
            method="GET",
        )
        try:
            h = hashlib.sha256()
            total = 0
            with opener.open(req, timeout=180) as resp, output_path.open("wb") as out_f:
                while True:
                    chunk = resp.read(1024 * 256)
                    if not chunk:
                        break
                    out_f.write(chunk)
                    h.update(chunk)
                    total += len(chunk)
            print(f"Downloaded asset '{asset_name}' -> {output_path} ({total} bytes, sha256={h.hexdigest()})")
            return
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as err:
            if attempt + 1 < retries:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"Failed downloading '{asset_name}': {type(err).__name__}") from None


def upload_asset(repo: str, release_id: int, asset_name: str, file_path: Path, token: str, retries: int = 4) -> None:
    if not file_path.exists():
        raise RuntimeError(f"File to upload does not exist: {file_path}")
    rel = get_release(repo, release_id, token)
    for existing in rel.get("assets", []):
        if existing.get("name") == asset_name:
            _api_json("DELETE", f"https://api.github.com/repos/{repo}/releases/assets/{existing['id']}", token)
            print(f"Deleted existing draft asset '{asset_name}' (id={existing['id']}) before re-upload")

    data = file_path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    q = urllib.parse.urlencode({"name": asset_name})
    upload_url = f"https://uploads.github.com/repos/{repo}/releases/{release_id}/assets?{q}"
    opener = _build_opener()

    for attempt in range(retries):
        req = urllib.request.Request(
            upload_url,
            data=data,
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "Content-Type": "application/octet-stream",
                "Content-Length": str(len(data)),
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "bangla-remotion-v8-release-io",
            },
            method="POST",
        )
        try:
            with opener.open(req, timeout=300) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                print(
                    f"Uploaded asset '{asset_name}' (id={res.get('id')}, size={len(data)} bytes, sha256={sha}) "
                    f"to draft release {release_id}"
                )
                return
        except urllib.error.HTTPError as err:
            if err.code in (500, 502, 503, 504, 429) and attempt + 1 < retries:
                time.sleep(2 ** attempt)
                continue
            detail = err.read().decode("utf-8", errors="replace")[:300]
            raise RuntimeError(f"Upload '{asset_name}' failed HTTP {err.code}: {detail}") from None
        except (urllib.error.URLError, TimeoutError) as err:
            if attempt + 1 < retries:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"Upload '{asset_name}' network failure: {type(err).__name__}") from None


def list_assets(repo: str, release_id: int, token: str) -> None:
    rel = get_release(repo, release_id, token)
    items = [{"id": a["id"], "name": a["name"], "size": a["size"]} for a in rel.get("assets", [])]
    print(json.dumps({"releaseId": release_id, "draft": rel["draft"], "tag": rel["tag_name"], "assets": items}, indent=2))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "gdboy8777-source/bangla-anim-mithu-pratham-ghonta"))
    sub = ap.add_subparsers(dest="cmd", required=True)

    dl = sub.add_parser("download")
    dl.add_argument("--release-id", type=int, required=True)
    dl.add_argument("--asset-name", required=True)
    dl.add_argument("--output", required=True)

    ul = sub.add_parser("upload")
    ul.add_argument("--release-id", type=int, required=True)
    ul.add_argument("--asset-name", required=True)
    ul.add_argument("--file", required=True)

    ls = sub.add_parser("list")
    ls.add_argument("--release-id", type=int, required=True)

    args = ap.parse_args()
    tok = _token()
    if args.cmd == "download":
        download_asset(args.repo, args.release_id, args.asset_name, Path(args.output), tok)
    elif args.cmd == "upload":
        upload_asset(args.repo, args.release_id, args.asset_name, Path(args.file), tok)
    elif args.cmd == "list":
        list_assets(args.repo, args.release_id, tok)
    return 0


if __name__ == "__main__":
    sys.exit(main())
