"""
Users 模块专用 conftest
"""

import pytest


@pytest.fixture
def user_id():
    """有效的用户 ID"""
    return 1


@pytest.fixture
def invalid_user_id():
    """无效的用户 ID（不存在）"""
    return 9999


@pytest.fixture
def new_post_payload():
    """创建文章的请求体"""
    return {
        "title": "Test Post Title",
        "body": "This is a test post body for API testing.",
        "userId": 1,
    }
