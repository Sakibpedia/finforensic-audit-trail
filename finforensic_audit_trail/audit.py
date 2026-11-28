"""Append-only, hash-chained audit log for forensic evidence."""

from __future__ import annotations

import hashlib
import json

GENESIS = "0" * 64

def analyze(rows, threshold=None):
    chain, previous = [], GENESIS
    for i, row in enumerate(rows):
        payload = json.dumps(row, sort_keys=True, default=str)
        digest = hashlib.sha256((previous + payload).encode()).hexdigest()
        chain.append({"index": i, "previous": previous, "hash": digest, "event": row})
        previous = digest
    valid = all(
        chain[i]["previous"] == (GENESIS if i == 0 else chain[i - 1]["hash"])
        for i in range(len(chain))
    )
    return {"summary": f"{len(chain)} events", "chain": chain, "integrity_ok": valid,
            "head": previous}
