from contextlib import closing
import json
import logging
from pathlib import Path
import sqlite3

import allure
import pytest

logger = logging.getLogger(__name__)

QUERY_SQL = """
    SELECT `table A`.*, `table B`.`create_time`
    FROM `table A`
    LEFT JOIN `table B`
    ON `table A`.`sequence_id` = `table B`.`sequence_id`
    AND `table B`.`create_time` = (
        SELECT MAX(`create_time`)
        FROM `table B` AS `max_create_time`
        WHERE `max_create_time`.`sequence_id` = `table A`.`sequence_id`
    )
    WHERE `table A`.`id` = 'A123';
"""

EXPECTED_COLUMNS = ["id", "sequence_id", "create_time"]
EXPECTED_ROWS = [
    ("A123", "121", "2024-09-02 15:17:51"),
    ("A123", "131", "2024-03-25 11:11:24"),
    ("A123", "141", None),
]


@allure.feature("Question 2 - SQL 查詢驗證")
@allure.title("Question_2：LEFT JOIN 保留最新 create_time 且篩選 id='A123'")
@allure.description(
    "1. table A 的每一筆 sequence_id 資料可能會對應到 table B 中的多筆資料，"
    "但只需要保留每個 sequence_id 對應的 table B 中 create_time 最新（降序排列）的那一筆資料。\n"
    "2. 只需要選取 id='A123' 的資料"
)
def test_query_latest_create_time() -> None:
    db_path = Path(__file__).resolve().parent / "Question_2.db"
    with closing(sqlite3.connect(db_path)) as conn:
        cur = conn.cursor()
        cur.execute(QUERY_SQL)
        columns = [desc[0] for desc in cur.description]
        rows = cur.fetchall()

    records = [dict(zip(columns, row, strict=True)) for row in rows]
    logger.info("Question 2 query result: %s", records)
    allure.attach(
        json.dumps(records, ensure_ascii=False, indent=2),
        name="Question_2_data",
        attachment_type=allure.attachment_type.JSON,
    )

    assert columns == EXPECTED_COLUMNS, f"預期欄位 {EXPECTED_COLUMNS}，實際為 {columns}"
    assert sorted(rows, key=lambda r: r[1]) == EXPECTED_ROWS, (
        f"查詢結果不符合預期：\n預期：{EXPECTED_ROWS}\n實際：{rows}"
    )


if __name__ == "__main__":
    pytest.main(["Question_2/Question_2.py"])
