"""Alert de-duplication: one ticket per distinct alert."""
import hashlib
import sqlite3
from pathlib import Path


def dedup_key(alert):
    # event time is part of the key so an alert that fires again after its
    # ticket was closed gets a fresh ticket instead of being swallowed
    parts = [alert.get("rule", ""), alert.get("host", ""), alert.get("src_ip", ""), str(alert.get("ts", ""))]
    return hashlib.sha1("|".join(parts).encode()).hexdigest()


class Store:
    """Remembers which alerts already have a ticket."""

    def __init__(self, path=":memory:"):
        if path != ":memory:":
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path))
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS seen (key TEXT PRIMARY KEY, ticket_id TEXT, created REAL)"
        )

    def seen(self, key):
        row = self.db.execute("SELECT ticket_id FROM seen WHERE key = ?", (key,)).fetchone()
        return row[0] if row else None

    def mark(self, key, ticket_id, created=0.0):
        self.db.execute(
            "INSERT OR REPLACE INTO seen (key, ticket_id, created) VALUES (?, ?, ?)",
            (key, ticket_id, created),
        )
        self.db.commit()
