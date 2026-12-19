"""資料庫遷移工具（同事已經寫好的程式，第 3 章才會用到）。

按照順序，把 app/migrations/ 裡的 SQL 檔套用到資料庫。

已經套用過的檔案會記錄在 schema_migrations 資料表裡，不會重複執行。
這就是工程師說「要跑 migration」時在做的事。

手動執行：  python -m app.migrate
"""

import os
from pathlib import Path

import psycopg

MIGRATIONS_DIR = Path(__file__).parent / "migrations"


def run_migrations(url: str) -> list[str]:
    applied_now = []
    with psycopg.connect(url) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version    TEXT PRIMARY KEY,
                applied_at TIMESTAMPTZ NOT NULL DEFAULT now()
            )
            """
        )
        done = {row[0] for row in conn.execute("SELECT version FROM schema_migrations")}

        for path in sorted(MIGRATIONS_DIR.glob("*.sql")):
            if path.name in done:
                continue
            print(f"[migrate] 套用 {path.name}", flush=True)
            conn.execute(path.read_text(encoding="utf-8"))
            conn.execute("INSERT INTO schema_migrations (version) VALUES (%s)", (path.name,))
            applied_now.append(path.name)

    if not applied_now:
        print("[migrate] 資料庫已是最新狀態", flush=True)
    return applied_now


if __name__ == "__main__":
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise SystemExit("請先設定 DATABASE_URL")
    run_migrations(database_url)
