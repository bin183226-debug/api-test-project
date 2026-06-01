"""
全局 conftest
定义所有测试模块共享的 fixture
"""

import pytest
from utils.api_client import APIClient


@pytest.fixture(scope="session")
def api():
    """
    全局 API 客户端（session 级别）
    整个测试会话只创建一次，所有用例共享
    """
    client = APIClient()
    yield client
    client.session.close()


@pytest.fixture(scope="function")
def random_user_payload():
    """
    随机用户请求体
    每次调用生成不同的测试数据
    """
    import random
    return {
        "name": f"TestUser_{random.randint(1000, 9999)}",
        "username": f"testuser_{random.randint(1000, 9999)}",
        "email": f"test_{random.randint(1000, 9999)}@example.com",
        "phone": "1-770-736-8031",
        "website": "test.org",
        "company": {
            "name": "Test Corp",
            "catchPhrase": "Testing is believing",
            "bs": "quality assurance"
        },
        "address": {
            "street": "Test Street",
            "suite": "Apt. 123",
            "city": "Test City",
            "zipcode": "12345",
        }
    }
