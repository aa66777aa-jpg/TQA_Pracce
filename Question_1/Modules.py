from collections.abc import Sequence
import json
import logging
import os
from typing import Any

import allure
import requests

logger = logging.getLogger(__name__)

BASE_URL = "https://wheelroute.gov.taipei/wheelrouteApi/api/facility/Get"
DEFAULT_TIMEOUT = float(os.getenv("WHEELROUTE_TIMEOUT", "10"))
LOCATION_ONLY_TYPES = frozenset({11, 12, 13})
NULL_DIMENSION_TYPES = frozenset({15})

session = requests.Session()


def get_facilitytype(
    title: str,
    facilitytype: int,
    expected_codes: Sequence[int] = (200,),
    timeout: float = DEFAULT_TIMEOUT,
) -> dict[str, Any]:
    """呼叫輪行臺北開放 API 並驗證狀態碼與第一筆資料 Schema。"""
    url = f"{BASE_URL}/{facilitytype}"
    response = session.get(url, timeout=timeout)

    assert response.status_code in expected_codes, (
        f"{title}：預期狀態碼 {list(expected_codes)}，實際為 {response.status_code}"
    )

    payload = response.json()
    assert isinstance(payload, list) and len(payload) > 0, (
        f"{title}：預期回傳非空 JSON 陣列，實際為 {type(payload).__name__} (len={len(payload) if isinstance(payload, list) else 'N/A'})"
    )

    first_data = payload[0]
    assert isinstance(first_data, dict), f"{title}：第一筆資料應為 dict"

    logger.info("facilitytype=%s first_data=%s", facilitytype, first_data)
    allure.attach(
        json.dumps(first_data, ensure_ascii=False, indent=2),
        name=title,
        attachment_type=allure.attachment_type.JSON,
    )

    # 驗證所有必要欄位存在且型態正確
    assert isinstance(first_data["kind"], str)
    assert isinstance(first_data["kname"], str)

    if facilitytype in LOCATION_ONLY_TYPES:
        assert isinstance(first_data["location"], str)
    else:
        assert isinstance(first_data["lon"], str)
        assert isinstance(first_data["lat"], str)
        assert isinstance(first_data["X"], str)
        assert isinstance(first_data["Y"], str)

    if facilitytype in NULL_DIMENSION_TYPES:
        assert first_data["width"] is None
        assert first_data["slope"] is None
    else:
        assert isinstance(first_data["width"], (int, float))
        assert isinstance(first_data["slope"], (int, float))

    return first_data


def verify_invalid_facilitytype(
    title: str,
    facilitytype: int | str,
    expected_codes: Sequence[int] = (204, 400, 404),
    timeout: float = DEFAULT_TIMEOUT,
) -> None:
    """負向情境測試：驗證 API 面對無效參數時不會回傳錯誤的 200 資料。"""
    url = f"{BASE_URL}/{facilitytype}"
    response = session.get(url, timeout=timeout)

    detail = {
        "facilitytype": facilitytype,
        "status_code": response.status_code,
        "body": response.text[:200],
    }
    logger.info("negative case %s -> %s", title, detail)
    allure.attach(
        json.dumps(detail, ensure_ascii=False, indent=2),
        name=title,
        attachment_type=allure.attachment_type.JSON,
    )

    assert response.status_code in expected_codes, (
        f"{title}：預期錯誤或無資料狀態碼 {list(expected_codes)}，實際為 {response.status_code}"
    )
    if response.status_code == 204:
        assert response.text == "", f"{title}：204 回應主體應為空字串"
