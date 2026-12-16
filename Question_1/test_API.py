from Modules import *

@pytest.mark.parametrize(
    argnames='title, facilitytype',
    argvalues=[
        ('1 斜坡道', 1),
        ('3 路外停車場無障礙電梯', 3),
        ('4 公園', 4),
        ('7 捷運站出入口及公園無障礙出入口點位資料', 7),
        ('8 友善店家', 8),
        ('9 無障礙廁所', 9),
        ('11 人行道', 11),
        ('12 標線型人行道', 12),
        ('13 行穿線', 13),
        ('14 身障設施', 14),
        ('15 路邊停車場', 15),
        ('16 路邊停車格', 16),
        ('18 公車站', 18),
        ('20 捷運站', 20),
        ('模擬無效的參數或請求，驗證系統是否能夠正確處理錯誤', 87)
        ]
    )
@allure.description(
        '''
        facility type 代號：\n
        1 斜坡道、3 路外停車場無障礙電梯、4 公園、7 捷運站出入口及公園無障礙出入口點位資料、8 友善店家、9 無障礙廁所、11 人行道、12 標線型人行道、13 行穿線、14 身障設施、15 路邊停車場、16 路邊停車格、18 公車站、20 捷運站。\n
        範例：https://wheelroute.gov.taipei/wheelrouteApi/api/facility/Get/7
        '''
    )
def test_Run(title:str, facilitytype:int):
    Get_facilitytype(title, facilitytype)

if __name__ == "__main__":
    pytest.main([r'Question_1\test_API.py'])