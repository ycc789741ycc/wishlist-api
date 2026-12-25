"""資料存取模組（同事已經寫好的程式，第 3 章才會用到）。

- 沒有設定 DATABASE_URL：存在記憶體裡（服務一重啟，資料就消失）
- 有設定 DATABASE_URL：存在 PostgreSQL 資料庫裡（重啟也還在）

兩種存法提供一樣的功能，資料都用 dict 表示：
    store.list()          列出所有許願
    store.add({...})      新增一筆，回傳含 id 的資料
    store.vote(id)        票數 +1，找不到回傳 None
    store.delete(id)      刪除，成功回傳 True

使用方式：
    from app.storage import get_store
    store = get_store()
"""

import os


class MemoryStore:
    name = "memory"

    def __init__(self):
        self._rows: dict[int, dict] = {}
        self._next_id = 1

    def setup(self):
        pass

    def reset(self):
        self.__init__()

    def list(self) -> list[dict]:
        return [dict(row) for row in self._rows.values()]

    def add(self, data: dict) -> dict:
        row = {"id": self._next_id, "votes": 0, **data}
        self._rows[row["id"]] = row
        self._next_id += 1
        return dict(row)

    def vote(self, wish_id: int) -> dict | None:
        row = self._rows.get(wish_id)
        if row is None:
            return None
        row["votes"] += 1
        return dict(row)

    def delete(self, wish_id: int) -> bool:
        return self._rows.pop(wish_id, None) is not None


class PostgresStore:
    name = "postgres"

    def __init__(self, url: str):
        self.url = url

    def _connect(self):
        import psycopg
        from psycopg.rows import dict_row

        return psycopg.connect(self.url, row_factory=dict_row)

    def setup(self):
        # 服務啟動時，先把資料庫結構更新到最新（套用 app/migrations/ 裡的檔案）
        from app.migrate import run_migrations

        run_migrations(self.url)

    def reset(self):
        with self._connect() as conn:
            conn.execute("TRUNCATE wishes RESTART IDENTITY")

    def list(self) -> list[dict]:
        with self._connect() as conn:
            return conn.execute("SELECT * FROM wishes ORDER BY id").fetchall()

    def add(self, data: dict) -> dict:
        from psycopg import sql

        # 依照傳進來的欄位組出 INSERT 語法，例如：
        # INSERT INTO wishes (title, description) VALUES (%(title)s, %(description)s)
        query = sql.SQL("INSERT INTO wishes ({cols}) VALUES ({vals}) RETURNING *").format(
            cols=sql.SQL(", ").join(map(sql.Identifier, data)),
            vals=sql.SQL(", ").join(map(sql.Placeholder, data)),
        )
        with self._connect() as conn:
            return conn.execute(query, data).fetchone()

    def vote(self, wish_id: int) -> dict | None:
        with self._connect() as conn:
            return conn.execute(
                "UPDATE wishes SET votes = votes + 1 WHERE id = %s RETURNING *",
                (wish_id,),
            ).fetchone()

    def delete(self, wish_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM wishes WHERE id = %s", (wish_id,))
        return cur.rowcount > 0


def get_store():
    url = os.getenv("DATABASE_URL")
    if url:
        print(f"Using PostgreSQL")
        return PostgresStore(url)
    print(f"Using Memory")
    return MemoryStore()
