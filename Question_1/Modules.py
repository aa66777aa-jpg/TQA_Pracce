import pytest, allure, logging, requests

session = requests.Session()

def Get_facilitytype(title:str, facilitytype:int, code:list=[200]):
    try:
        # 我認為應該要很短的時間內就收到資料，所以 timeout 設定為 2 秒
        response = session.get(f"https://wheelroute.gov.taipei/wheelrouteApi/api/facility/Get/{facilitytype}", timeout=2, verify=False)

        # 確認 response 的 status_code 是否符合預期，assert status_code == 200
        status_code = response.status_code
        assert status_code in code, f'status_code = {status_code}'

        # 對於第一筆結果進行斷言(assertion)，確認資料正確性。無需針對所有結果項目進行測試。
        first_data = response.json()[0]
        logging.info(f"first_data = {first_data}")
        allure.attach(f'{first_data}', f'{title}', allure.attachment_type.JSON)
        
        # 將所有資料欄位的資料型態都進行斷言(assertion)，確認資料型態的正確性，同時也確保該筆資料參數確實存在。
        assert isinstance(first_data['kind'], str)
        assert isinstance(first_data['kname'], str)
        if facilitytype in [11,12,13]:
            assert isinstance(first_data['location'], str)
        else:
            assert isinstance(first_data['lon'], str)
            assert isinstance(first_data['lat'], str)
            assert isinstance(first_data['X'], str)
            assert isinstance(first_data['Y'], str)
        if facilitytype in [15]:
            assert first_data['width'] == None
            assert first_data['slope'] == None
        else:
            assert isinstance(first_data['width'], float)
            assert isinstance(first_data['slope'], float)

    except Exception as e:
        raise Exception(f'{title}，Fail！{e}')
    