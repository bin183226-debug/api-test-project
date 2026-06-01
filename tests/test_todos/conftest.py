"""
Todos 模块专用 conftest
"""

import pytest


@pytest.fixture
def todo_id():
    """有效的待办 ID"""
    return 1


@pytest.fixture
def invalid_todo_id():
    """无效的待办 ID"""
    return 99999


@pytest.fixture
def new_todo_payload():
    """创建待办的请求体"""
    return {
        "title": "Finish API test project",
        "completed": False,
        "userId": 1,
    }
