#!/usr/bin/env python3
"""vps-security-audit-lite (MIT) — Quick offline sshd_config hardening checker."""
from __future__ import annotations
import argparse, re
from pathlib import Path

def check_sshd(path: Path) -> list[str]:
    txt = path.read_text(encoding="utf-8", errors="ignore")
    issues = []
    if re.search(r"^\s*PermitRootLogin\s+yes\b", txt, re.M | re.I):
        issues.append("CRITICAL: PermitRootLogin yes")
    if re.search(r"^\s*PasswordAuthentication\s+yes\b", txt, re.M | re.I):
        issues.append("HIGH: PasswordAuthentication yes")
    return issues

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Quick offline sshd_config security checker (MIT).")
    p.add_argument("sshd_config", help="Path to sshd_config file")
    args = p.parse_args(argv)
    issues = check_sshd(Path(args.sshd_config))
    print(f"Found {len(issues)} SSH hardening issues:")
    for i in issues:
        print(f"  - {i}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
