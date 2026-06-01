"""
Posts 模块专用 conftest
"""

import pytest


@pytest.fixture
def post_id():
    """有效的文章 ID"""
    return 1


@pytest.fixture
def invalid_post_id():
    """无效的文章 ID"""
    return 99999


@pytest.fixture
def new_post_payload():
    """创建文章的请求体"""
    return {
        "title": "My Test Post",
        "body": "This is the body of my test post, written for API testing purposes.",
        "userId": 1,
    }


@pytest.fixture
def update_post_payload():
    """更新文章的请求体"""
    return {
        "id": 1,
        "title": "Updated Post Title",
        "body": "This post has been updated.",
        "userId": 1,
    }
