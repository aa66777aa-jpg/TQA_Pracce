import allure
import pytest

from Modules import get_facilitytype, verify_invalid_facilitytype

FACILITY_DESCRIPTION = (
    "facility type 代號：\n"
    "1 斜坡道、3 路外停車場無障礙電梯、4 公園、7 捷運站出入口及公園無障礙出入口點位資料、"
    "8 友善店家、9 無障礙廁所、11 人行道、12 標線型人行道、13 行穿線、14 身障設施、"
    "15 路邊停車場、16 路邊停車格、18 公車站、20 捷運站。\n"
    "範例：https://wheelroute.gov.taipei/wheelrouteApi/api/facility/Get/7"
)


@pytest.mark.parametrize(
    ("title", "facilitytype"),
    [
        ("1 斜坡道", 1),
        ("3 路外停車場無障礙電梯", 3),
        ("4 公園", 4),
        ("7 捷運站出入口及公園無障礙出入口點位資料", 7),
        ("8 友善店家", 8),
        pytest.param(
            "9 無障礙廁所",
            9,
            marks=pytest.mark.xfail(
                reason="外部公開 API 目前對 facilitytype=9 回傳 204 No Content（無資料）",
                strict=False,
            ),
        ),
        ("11 人行道", 11),
        ("12 標線型人行道", 12),
        ("13 行穿線", 13),
        ("14 身障設施", 14),
        ("15 路邊停車場", 15),
        ("16 路邊停車格", 16),
        ("18 公車站", 18),
        ("20 捷運站", 20),
    ],
)
@allure.feature("Question 1 - 輪行臺北 API")
@allure.story("正向情境：有效設施類別 Schema 與狀態碼驗證")
@allure.description(FACILITY_DESCRIPTION)
def test_valid_facilitytype(title: str, facilitytype: int) -> None:
    get_facilitytype(title, facilitytype)


@pytest.mark.parametrize(
    ("title", "facilitytype"),
    [
        ("無效數值代號（87）", 87),
        ("負數代號（-1）", -1),
        ("非數值字串參數（invalid）", "invalid"),
    ],
)
@allure.feature("Question 1 - 輪行臺北 API")
@allure.story("負向情境：無效參數錯誤處理驗證")
def test_invalid_facilitytype(title: str, facilitytype: int | str) -> None:
    verify_invalid_facilitytype(title, facilitytype)


if __name__ == "__main__":
    pytest.main(["Question_1/test_API.py"])
