-- 新增「優先度」欄位，1~5，預設 3
ALTER TABLE wishes ADD COLUMN priority INTEGER NOT NULL DEFAULT 3;
