"""Local SQLite storage foundation for generic listing records.

This module is intentionally storage-only: no collection, candidate profile,
network, scheduling, or external service behavior.
"""
import json
import sqlite3
from pathlib import Path


class ListingStore:
    def __init__(self, path):
        self.path = Path(path)

    @staticmethod
    def _record_key(record):
        if not isinstance(record, dict):
            raise TypeError("record must be a dictionary")
        url = record.get("url")
        if isinstance(url, str) and url.strip():
            return "url:" + url.strip()
        source_id = record.get("source_id")
        source_job_id = record.get("source_job_id")
        if (isinstance(source_id, str) and source_id.strip()
                and isinstance(source_job_id, str) and source_job_id.strip()):
            return "source:" + source_id.strip() + ":" + source_job_id.strip()
        raise ValueError("record requires url or source_id and source_job_id")

    def _connect(self):
        conn = sqlite3.connect(str(self.path))
        conn.execute("""
            CREATE TABLE IF NOT EXISTS listings (
                record_key TEXT PRIMARY KEY,
                payload TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        return conn

    def save(self, record):
        key = self._record_key(record)
        try:
            payload = json.dumps(record, ensure_ascii=False, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError("record is not JSON-serializable") from exc
        with self._connect() as conn:
            conn.execute("""
                INSERT INTO listings(record_key, payload)
                VALUES (?, ?)
                ON CONFLICT(record_key) DO UPDATE SET
                    payload=excluded.payload,
                    updated_at=CURRENT_TIMESTAMP
            """, (key, payload))
        return key

    def get(self, record_key):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT payload FROM listings WHERE record_key=?", (record_key,)
            ).fetchone()
        return json.loads(row[0]) if row else None

    def list_records(self):
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT payload FROM listings ORDER BY created_at, record_key"
            ).fetchall()
        return [json.loads(row[0]) for row in rows]

    def delete(self, record_key):
        with self._connect() as conn:
            cursor = conn.execute("DELETE FROM listings WHERE record_key=?", (record_key,))
        return cursor.rowcount > 0

    def count(self):
        with self._connect() as conn:
            row = conn.execute("SELECT COUNT(*) FROM listings").fetchone()
        return row[0]
