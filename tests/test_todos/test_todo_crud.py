"""
Todos 模块 - CRUD 接口测试
测试 JSONPlaceholder /todos 接口的各种场景
"""

import pytest
from configs.config import config
from utils.assertions import assertions


# ============================================================
#  GET /todos - 获取待办列表
# ============================================================

class TestGetTodos:
    """获取待办列表相关测试"""

    @pytest.mark.smoke
    def test_get_all_todos(self, api):
        """TC-T001: 获取全部待办列表"""
        response = api.get("/todos")

        assertions.assert_status_code(response, 200)
        assertions.assert_response_is_list(response, min_length=1)

        data = response.json()
        assert len(data) == config.TOTAL_TODOS, (
            f"待办数量不匹配: 期望 {config.TOTAL_TODOS}, 实际 {len(data)}"
        )

    @pytest.mark.smoke
    def test_get_todo_by_id(self, api, todo_id):
        """TC-T002: 根据 ID 获取单个待办"""
        response = api.get(f"/todos/{todo_id}")

        assertions.assert_status_code(response, 200)
        assertions.assert_json_keys_exist(response, ["id", "title", "completed", "userId"])
        assertions.assert_json_value(response, "id", todo_id)

    def test_get_todo_fields_type(self, api, todo_id):
        """TC-T003: 验证待办字段数据类型"""
        response = api.get(f"/todos/{todo_id}")
        data = response.json()

        assert isinstance(data["id"], int), "id 应为整数"
        assert isinstance(data["title"], str), "title 应为字符串"
        assert isinstance(data["completed"], bool), "completed 应为布尔值"
        assert isinstance(data["userId"], int), "userId 应为整数"

    def test_get_nonexistent_todo(self, api, invalid_todo_id):
        """TC-T004: 获取不存在的待办"""
        response = api.get(f"/todos/{invalid_todo_id}")

        assertions.assert_status_code(response, 404)

    @pytest.mark.parametrize("todo_id", [1, 100, 200])
    def test_get_todo_boundary_ids(self, api, todo_id):
        """TC-T005: 边界值测试"""
        response = api.get(f"/todos/{todo_id}")

        assertions.assert_status_code(response, 200)
        assertions.assert_json_value(response, "id", todo_id)


# ============================================================
#  GET /todos?completed=true/false - 按状态过滤
# ============================================================

class TestFilterTodos:
    """待办过滤测试"""

    def test_filter_completed_todos(self, api):
        """TC-T006: 过滤已完成的待办"""
        response = api.get("/todos", params={"completed": "true"})

        assertions.assert_status_code(response, 200)
        data = response.json()

        assert len(data) > 0, "应有已完成的待办"
        for todo in data:
            assert todo["completed"] is True, (
                f"待办 {todo['id']} 应为已完成状态"
            )

    def test_filter_incomplete_todos(self, api):
        """TC-T007: 过滤未完成的待办"""
        response = api.get("/todos", params={"completed": "false"})

        assertions.assert_status_code(response, 200)
        data = response.json()

        assert len(data) > 0, "应有未完成的待办"
        for todo in data:
            assert todo["completed"] is False, (
                f"待办 {todo['id']} 应为未完成状态"
            )

    @pytest.mark.parametrize("user_id", [1, 5, 10])
    def test_filter_todos_by_user_id(self, api, user_id):
        """TC-T008: 按 userId 过滤待办"""
        response = api.get("/todos", params={"userId": user_id})

        assertions.assert_status_code(response, 200)
        data = response.json()

        assert len(data) > 0, f"用户 {user_id} 应有待办"
        for todo in data:
            assert todo["userId"] == user_id


# ============================================================
#  数据驱动测试 - 多用户多状态组合
# ============================================================

class TestTodoDataDriven:
    """数据驱动测试：多用户 × 多状态组合"""

    @pytest.mark.parametrize("user_id,completed", [
        (1, True),
        (1, False),
        (5, True),
        (5, False),
        (10, True),
        (10, False),
    ])
    def test_filter_by_user_and_status(self, api, user_id, completed):
        """TC-T009: 数据驱动 - 不同用户的不同完成状态"""
        response = api.get("/todos", params={
            "userId": user_id,
            "completed": str(completed).lower(),
        })

        assertions.assert_status_code(response, 200)
        data = response.json()

        for todo in data:
            assert todo["userId"] == user_id
            assert todo["completed"] == completed

    @pytest.mark.parametrize("user_id", range(1, 11))
    def test_each_user_has_todos(self, api, user_id):
        """TC-T010: 验证每个用户（1-10）都有待办数据"""
        response = api.get("/todos", params={"userId": user_id})
        data = response.json()

        assert len(data) > 0, f"用户 {user_id} 应有待办数据"


# ============================================================
#  POST /todos - 创建待办
# ============================================================

class TestCreateTodo:
    """创建待办相关测试"""

    @pytest.mark.smoke
    def test_create_todo(self, api, new_todo_payload):
        """TC-T011: 创建新待办"""
        response = api.post("/todos", json=new_todo_payload)

        assertions.assert_status_code(response, 201)

        data = response.json()
        assert "id" in data
        assert data["title"] == new_todo_payload["title"]
        assert data["completed"] == new_todo_payload["completed"]
        assert data["userId"] == new_todo_payload["userId"]

    def test_create_completed_todo(self, api):
        """TC-T012: 创建已完成的待办"""
        payload = {
            "title": "Already done task",
            "completed": True,
            "userId": 1,
        }
        response = api.post("/todos", json=payload)

        assertions.assert_status_code(response, 201)
        assert response.json()["completed"] is True

    def test_create_todo_title_not_empty(self, api):
        """TC-T013: 验证创建待办的 title 不为空"""
        payload = {"title": "Non-empty title", "completed": False, "userId": 1}
        response = api.post("/todos", json=payload)

        data = response.json()
        assert len(data["title"]) > 0, "title 不应为空字符串"
