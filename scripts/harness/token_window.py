#!/usr/bin/env python3
"""Read-only check of the rolling 24-hour token limit shared by every project and key. Exit 0 means it fits."""

from __future__ import annotations

import argparse
import json
import math
import sqlite3
import time
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DAY = 86400


def attempts(root: Path) -> list[tuple[float, int]]:
    """(reserved_at, tokens) per attempt; an unknown actual count keeps the reservation, as the guard does."""
    rows: list[tuple[float, int]] = []
    for path in sorted(root.glob("projects/*/artifacts/evals/live/provider-usage.sqlite")):
        with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            found: dict[str, dict] = {}
            for row in db.execute("SELECT * FROM usage_events"):
                found.setdefault(row["attempt_id"], {})[row["event"]] = row
        for events in found.values():
            reserved, done = events["reserved"], events.get("completed")
            total = 0
            for side in ("input", "output"):
                actual = done[f"actual_{side}"] if done else None
                total += reserved[f"reserved_{side}"] if actual is None else actual
            rows.append((float(reserved["reserved_at"]), total))
    return rows


def check(root: Path, *, need: int, now: float) -> dict:
    policy = json.loads((root / "shared/policies/groq-free-campaign.json").read_text(encoding="utf-8"))
    limit = policy["free_limits"]["tokens_per_day"]
    active = sorted(row for row in attempts(root) if row[0] >= now - DAY)
    used = sum(tokens for _, tokens in active)
    ready_at = None
    rest = used
    if rest + need > limit and need <= limit:
        for reserved_at, tokens in active:
            rest -= tokens
            if rest + need <= limit:
                ready_at = math.floor(reserved_at) + DAY + 1
                break
    return {"used": used, "need": need, "limit": limit, "ready": used + need <= limit, "ready_at_epoch": ready_at}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--need", type=int, required=True)
    result = check(ROOT, need=parser.parse_args().need, now=time.time())
    print(json.dumps(result))
    return 0 if result["ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
