from pathlib import Path
import pytest, allure, logging, sqlite3

@allure.title('Question_2')
@allure.description(
        '''
        1. table A 的每一筆 sequence_id 資料可能會對應到 table B 中的多筆資料，但只需要保留每個 sequence_id 對應的 table B 中 create_time 最新（降序排列）的那一筆資料。\n
        2. 只需要選取 id='A123' 的資料
        '''
    )
def test_Run():
    db_path = Path(__file__).resolve().parent / 'Question_2.db'
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute('''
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
    ''')
    data = cur.fetchall()
    logging.info(f'data = {data}')
    allure.attach(f'{data}', f'Question_2_data', allure.attachment_type.JSON)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    pytest.main([r'Question_2\Question_2.py'])