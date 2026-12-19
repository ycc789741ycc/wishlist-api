-- 建立「許願」資料表
CREATE TABLE wishes (
    id          SERIAL PRIMARY KEY,
    title       TEXT    NOT NULL,
    description TEXT    NOT NULL DEFAULT '',
    votes       INTEGER NOT NULL DEFAULT 0
);
