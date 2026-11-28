"""Change history for listing records, using synthetic/local records only."""
import hashlib
import json
import sqlite3
from pathlib import Path

from .storage import ListingStore


class ListingHistory:
    def __init__(self, path):
        self.path = Path(path)
        self.store = ListingStore(path)

    @staticmethod
    def _serialize(record):
        if not isinstance(record, dict):
            raise TypeError("record must be a dictionary")
        try:
            return json.dumps(record, ensure_ascii=False, sort_keys=True, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError("record is not JSON-serializable") from exc

    def _connect(self):
        conn = sqlite3.connect(str(self.path))
        conn.execute("""
            CREATE TABLE IF NOT EXISTS listing_history (
                observation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                record_key TEXT NOT NULL,
                digest TEXT NOT NULL,
                payload TEXT NOT NULL,
                observed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (record_key, digest)
            )
        """)
        columns = {row[1] for row in conn.execute("PRAGMA table_info(listing_history)")}
        if "observation_id" not in columns:
            # Migrate the original composite-primary-key schema while preserving rows.
            conn.execute("""
                CREATE TABLE listing_history_new (
                    observation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    record_key TEXT NOT NULL,
                    digest TEXT NOT NULL,
                    payload TEXT NOT NULL,
                    observed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE (record_key, digest)
                )
            """)
            conn.execute("""
                INSERT INTO listing_history_new(record_key,digest,payload,observed_at)
                SELECT record_key,digest,payload,observed_at
                FROM listing_history ORDER BY observed_at, rowid
            """)
            conn.execute("DROP TABLE listing_history")
            conn.execute("ALTER TABLE listing_history_new RENAME TO listing_history")
        return conn

    def record_observation(self, record):
        key = self.store._record_key(record)
        payload = self._serialize(record)
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        with self._connect() as conn:
            row = conn.execute(
                "SELECT digest FROM listing_history WHERE record_key=? "
                "ORDER BY observation_id DESC LIMIT 1", (key,)
            ).fetchone()
            if row and row[0] == digest:
                return {"record_key": key, "changed": False, "digest": digest}
            conn.execute(
                "INSERT OR IGNORE INTO listing_history(record_key,digest,payload) "
                "VALUES (?,?,?)", (key, digest, payload)
            )
        self.store.save(record)
        return {"record_key": key, "changed": True, "digest": digest}

    def history(self, record_key):
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT payload, observed_at, digest FROM listing_history "
                "WHERE record_key=? ORDER BY observation_id", (record_key,)
            ).fetchall()
        return [{"payload": json.loads(row[0]), "observed_at": row[1],
                 "digest": row[2]} for row in rows]

    def count_observations(self, record_key=None):
        with self._connect() as conn:
            if record_key is None:
                row = conn.execute("SELECT COUNT(*) FROM listing_history").fetchone()
            else:
                row = conn.execute("SELECT COUNT(*) FROM listing_history WHERE record_key=?",
                                   (record_key,)).fetchone()
        return row[0]
