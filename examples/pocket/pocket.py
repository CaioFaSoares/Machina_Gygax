#!/usr/bin/env python3
"""Pocket — a personal bookmark CLI.

Standard library only. The database is a local SQLite file.
"""

from __future__ import annotations

import argparse
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


def connect(path: str | Path) -> sqlite3.Connection:
    connection = sqlite3.connect(str(path))
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS bookmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            title TEXT NOT NULL,
            tag TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL
        )
        """
    )
    return connection


def add(connection: sqlite3.Connection, url: str, title: str, tag: str = "") -> int:
    if not url.strip():
        raise ValueError("url is required")
    created = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    cursor = connection.execute(
        "INSERT INTO bookmarks (url, title, tag, created_at) VALUES (?, ?, ?, ?)",
        (url.strip(), title.strip() or url.strip(), tag.strip(), created),
    )
    connection.commit()
    return int(cursor.lastrowid)


def rows(connection: sqlite3.Connection, query: str | None = None) -> list[sqlite3.Row]:
    if query:
        pattern = f"%{query}%"
        return list(connection.execute(
            "SELECT * FROM bookmarks WHERE url LIKE ? OR title LIKE ? OR tag LIKE ? ORDER BY id",
            (pattern, pattern, pattern),
        ))
    return list(connection.execute("SELECT * FROM bookmarks ORDER BY id"))


def remove(connection: sqlite3.Connection, bookmark_id: int) -> bool:
    cursor = connection.execute("DELETE FROM bookmarks WHERE id = ?", (bookmark_id,))
    connection.commit()
    return cursor.rowcount > 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pocket — a personal bookmark CLI")
    parser.add_argument("--db", default="pocket.db", help="SQLite database path (default: pocket.db)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a bookmark")
    p_add.add_argument("url")
    p_add.add_argument("--title", default="")
    p_add.add_argument("--tag", default="")

    p_list = sub.add_parser("list", help="list bookmarks")

    p_search = sub.add_parser("search", help="search url, title or tag")
    p_search.add_argument("query")

    p_remove = sub.add_parser("remove", help="remove a bookmark by id")
    p_remove.add_argument("id", type=int)

    args = parser.parse_args(argv)
    connection = connect(args.db)
    try:
        if args.command == "add":
            bookmark_id = add(connection, args.url, args.title, args.tag)
            print(bookmark_id)
        elif args.command == "list":
            for row in rows(connection):
                print(f"{row['id']}\t{row['title']}\t{row['url']}\t{row['tag']}")
        elif args.command == "search":
            for row in rows(connection, args.query):
                print(f"{row['id']}\t{row['title']}\t{row['url']}\t{row['tag']}")
        elif args.command == "remove":
            removed = remove(connection, args.id)
            print("removed" if removed else "not found")
            return 0 if removed else 1
    finally:
        connection.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
