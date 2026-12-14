#!/usr/bin/env python3
"""
Cryptographic Provenance & Append-Only Evidence Tree Verifier
Author: William M. W. Newell
Validates:
  1. SHA-256 and SHA-512 file digests against Asymmetric_Benevolence_SHA256_Manifest.json
  2. Append-only hash chain integrity in evidence-tree/nodes.jsonl
  3. Presence of mandatory governance files (AGENTS.md, llms.txt, CITATION.cff, README.md)
"""

import hashlib
import json
import sys
from pathlib import Path


def compute_entry_hash(entry: dict) -> str:
    canonical = json.dumps(
        {k: v for k, v in entry.items() if k != "entry_sha256"},
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def verify_files(repo_root: Path) -> bool:
    manifest_path = repo_root / "Asymmetric_Benevolence_SHA256_Manifest.json"
    if not manifest_path.exists():
        print("[FAIL] Missing Asymmetric_Benevolence_SHA256_Manifest.json")
        return False

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    all_ok = True
    for doc in manifest.get("documents", []):
        rel_path = doc["filename"]
        fpath = repo_root / rel_path
        if not fpath.exists():
            print(f"[FAIL] Missing tracked file: {rel_path}")
            all_ok = False
            continue
        data = fpath.read_bytes()
        s256 = hashlib.sha256(data).hexdigest()
        s512 = hashlib.sha512(data).hexdigest()
        if s256 != doc["sha256"] or s512 != doc["sha512"]:
            print(f"[FAIL] Hash mismatch on {rel_path}")
            all_ok = False
        else:
            print(f"[OK]   File verified: {rel_path} ({len(data)} bytes)")
    return all_ok


def verify_evidence_tree(repo_root: Path) -> bool:
    jsonl_path = repo_root / "evidence-tree" / "nodes.jsonl"
    if not jsonl_path.exists():
        print("[FAIL] Missing evidence-tree/nodes.jsonl")
        return False

    lines = [ln.strip() for ln in jsonl_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        print("[FAIL] evidence-tree/nodes.jsonl is empty")
        return False

    prev_hash = None
    seen_ids = set()
    all_ok = True

    for idx, line in enumerate(lines):
        node = json.loads(line)
        nid = node["node_id"]
        if nid in seen_ids:
            print(f"[FAIL] Duplicate node_id detected: {nid}")
            all_ok = False
        seen_ids.add(nid)

        expected_hash = compute_entry_hash(node)
        if node.get("entry_sha256") != expected_hash:
            print(f"[FAIL] {nid}: entry_sha256 mismatch (expected {expected_hash}, got {node.get('entry_sha256')})")
            all_ok = False

        if idx > 0 and node.get("parent_sha256") != prev_hash:
            print(f"[FAIL] {nid}: broken chain link (parent_sha256 {node.get('parent_sha256')} != prev {prev_hash})")
            all_ok = False

        print(f"[OK]   Node verified: {nid} -> {node['target_address']} ({expected_hash[:16]}...)")
        prev_hash = expected_hash

    return all_ok


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    print("=== Asymmetric Benevolence Integrity & Evidence Tree Audit ===")

    required = ["AGENTS.md", "llms.txt", "CITATION.cff", "README.md"]
    gov_ok = True
    for req in required:
        if not (repo_root / req).exists():
            print(f"[FAIL] Missing required governance file: {req}")
            gov_ok = False
        else:
            print(f"[OK]   Governance file present: {req}")

    files_ok = verify_files(repo_root)
    tree_ok = verify_evidence_tree(repo_root)

    if gov_ok and files_ok and tree_ok:
        print("\n[PASS] All corpus digests and Evidence Tree hash chains verified.")
        return 0
    print("\n[ERROR] Verification failed.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
