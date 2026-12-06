#!/usr/bin/env python3
# Copyright (c) 2026 IETF Trust and the persons identified as authors of the code.
# All rights reserved. Licensed under the Revised BSD License (TLP 5.0 Section 4.c).
"""Verify committed CP/CPS source snapshots and optionally fetch live upstream copies.

Usage:
  python scripts/fetch_sources.py                 # Verify committed source/* & examples/* digests
  python scripts/fetch_sources.py --fetch         # Download upstream copies to source/_fetched/ and compare SHA-256
  python scripts/fetch_sources.py --fetch --dest DIR [--overwrite]
"""

import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_committed(repo_root: str, manifest: dict) -> int:
    source_dir = os.path.join(repo_root, "source")
    examples_dir = os.path.join(repo_root, "examples")
    failures = 0

    print("=== Verifying Committed source/* Snapshots Against SOURCE-MANIFEST.json ===")
    for entry in manifest.get("vectors", []):
        src_name = entry["source"]
        vec_name = entry["vector"]
        src_path = os.path.join(source_dir, src_name)
        vec_path = os.path.join(examples_dir, vec_name)

        if not os.path.isfile(src_path):
            print(f"  MISSING: source/{src_name}", file=sys.stderr)
            failures += 1
            continue

        actual_src_sha = sha256_bytes(open(src_path, "rb").read())
        if actual_src_sha != entry["source_sha256"]:
            print(
                f"  MISMATCH: source/{src_name}\n"
                f"    expected: {entry['source_sha256']}\n"
                f"    actual:   {actual_src_sha}",
                file=sys.stderr,
            )
            failures += 1
            continue

        vec_doc = json.load(open(vec_path, "r", encoding="utf-8"))
        if vec_doc.get("state_digest_sha256") != entry["state_digest_sha256"]:
            print(f"  MISMATCH: examples/{vec_name} state_digest_sha256", file=sys.stderr)
            failures += 1
            continue

        print(f"  OK: {src_name} ({actual_src_sha[:16]}...)")

    return failures


def fetch_upstream(repo_root: str, manifest: dict, dest_dir: str, overwrite: bool) -> int:
    os.makedirs(dest_dir, exist_ok=True)
    source_dir = os.path.join(repo_root, "source")
    resolving_to_committed = os.path.abspath(dest_dir) == os.path.abspath(source_dir)

    print(f"\n=== Fetching Upstream CP/CPS Sources Into {dest_dir} ===")
    for entry in manifest.get("vectors", []):
        src_name = entry["source"]
        url = entry.get("direct_download_uri")
        repo_uri = entry.get("repository_uri")
        expected_sha = entry["source_sha256"]

        if not url:
            if repo_uri:
                print(f"  PORTAL-ONLY: {src_name} -> {repo_uri} ({entry.get('fetch_note', '')})")
            else:
                print(f"  LOCAL-ONLY:  {src_name} ({entry.get('fetch_note', '')})")
            continue

        out_path = os.path.join(dest_dir, src_name)
        if resolving_to_committed and os.path.exists(out_path) and not overwrite:
            print(f"  SKIP (exists; pass --overwrite to replace committed file): {out_path}")
            continue

        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "draft-plevy-lamps-rfc3647-json-source-verifier/1.0"},
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            print(f"  WARN (network fetch failed): {src_name} <- {url} ({exc})")
            continue

        fetched_sha = sha256_bytes(data)
        if resolving_to_committed and fetched_sha != expected_sha and not overwrite:
            print(
                f"  DRIFT (not overwriting committed snapshot): {src_name}\n"
                f"    manifest sha256: {expected_sha}\n"
                f"    upstream sha256: {fetched_sha}"
            )
            continue

        with open(out_path, "wb") as fh:
            fh.write(data)

        status = "EXACT-MATCH" if fetched_sha == expected_sha else "UPSTREAM-UPDATED"
        print(f"  {status}: {src_name} ({len(data)} bytes, sha256={fetched_sha[:16]}...)")

    return 0


def main() -> int:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    manifest_path = os.path.join(repo_root, "examples", "SOURCE-MANIFEST.json")
    default_dest = os.path.join(repo_root, "source", "_fetched")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fetch", action="store_true", help="Download upstream documents for entries with direct_download_uri")
    parser.add_argument("--dest", default=default_dest, help="Destination directory for --fetch (default: source/_fetched)")
    parser.add_argument("--overwrite", action="store_true", help="Allow --fetch to overwrite files when --dest points to source/")
    args = parser.parse_args()

    manifest = json.load(open(manifest_path, "r", encoding="utf-8"))
    failures = verify_committed(repo_root, manifest)
    if args.fetch:
        fetch_upstream(repo_root, manifest, os.path.abspath(args.dest), args.overwrite)

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
