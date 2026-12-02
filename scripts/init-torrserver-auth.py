#!/usr/bin/env python3
"""Create torrserver-data layout and config/accs.db for TorrServer HTTP auth (if missing)."""

from __future__ import annotations

import json
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_ROOT = REPO_ROOT / "torrserver-data"


def main() -> None:
    for sub in ("config", "torrents", "log"):
        (DATA_ROOT / sub).mkdir(parents=True, exist_ok=True)

    accs = DATA_ROOT / "config" / "accs.db"
    if accs.exists():
        print(f"Unchanged (already exists): {accs}", flush=True)
        return

    user = os.environ.get("TORRSERVER_USER", "lampa")
    password = os.environ.get("TORRSERVER_PASSWORD", "change-me")
    accs.write_text(
        json.dumps({user: password}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Created {accs} for user {user!r}.", flush=True)
    print("To change credentials later, edit or delete that file and restart TorrServer.", flush=True)


if __name__ == "__main__":
    main()
