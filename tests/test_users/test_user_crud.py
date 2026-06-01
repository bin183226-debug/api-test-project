"""
Users 模块 - CRUD 接口测试
测试 JSONPlaceholder /users 接口的各种场景

被测接口文档: https://jsonplaceholder.typicode.com/guide/
"""

import pytest
from configs.config import config
from utils.assertions import assertions


# ============================================================
#  GET /users - 获取用户列表
# ============================================================

class TestGetUsers:
    """获取用户列表相关测试"""

    @pytest.mark.smoke
    def test_get_all_users(self, api):
        """TC-U001: 获取全部用户列表，验证返回结构正确"""
        response = api.get("/users")

        assertions.assert_status_code(response, 200)
        assertions.assert_response_is_list(response, min_length=1)
        assertions.assert_response_time(response, max_seconds=3.0)

        # 验证返回数量与预期一致
        data = response.json()
        assert len(data) == config.TOTAL_USERS, (
            f"用户数量不匹配: 期望 {config.TOTAL_USERS}, 实际 {len(data)}"
        )

    @pytest.mark.smoke
    def test_get_user_by_id(self, api, user_id):
        """TC-U002: 根据 ID 获取单个用户，验证字段完整性"""
        response = api.get(f"/users/{user_id}")

        assertions.assert_status_code(response, 200)
        assertions.assert_json_keys_exist(response, [
            "id", "name", "username", "email", "phone", "website",
            "company", "address"
        ])
        assertions.assert_json_value(response, "id", user_id)

    def test_get_user_with_valid_id(self, api):
        """TC-U003: 使用有效 ID 获取用户，验证返回数据类型正确"""
        response = api.get("/users/5")
        data = response.json()

        assertions.assert_status_code(response, 200)
        assert isinstance(data["name"], str), "name 应为字符串类型"
        assert isinstance(data["email"], str), "email 应为字符串类型"
        assert "@" in data["email"], "email 格式应包含 @"
        assert isinstance(data["address"], dict), "address 应为字典类型"
        assert isinstance(data["company"], dict), "company 应为字典类型"

    def test_get_nonexistent_user(self, api, invalid_user_id):
        """TC-U004: 获取不存在的用户，验证返回 404"""
        response = api.get(f"/users/{invalid_user_id}")

        assertions.assert_status_code(response, 404)

    @pytest.mark.parametrize("user_id", [1, 5, 10])
    def test_get_user_boundary_ids(self, api, user_id):
        """TC-U005: 边界值测试 - 使用有效边界 ID 获取用户"""
        response = api.get(f"/users/{user_id}")

        assertions.assert_status_code(response, 200)
        assertions.assert_json_value(response, "id", user_id)

    def test_get_users_response_headers(self, api):
        """TC-U006: 验证响应头 Content-Type 正确"""
        response = api.get("/users")

        content_type = response.headers.get("Content-Type", "")
        assert "application/json" in content_type, (
            f"Content-Type 不正确: {content_type}"
        )


# ============================================================
#  GET /users?xxx - 查询参数过滤
# ============================================================

class TestFilterUsers:
    """用户查询过滤测试"""

    def test_filter_users_by_id(self, api):
        """TC-U007: 通过查询参数过滤用户"""
        response = api.get("/users", params={"id": 1})

        assertions.assert_status_code(response, 200)
        data = response.json()
        assert len(data) == 1, f"过滤 id=1 应返回 1 条记录，实际 {len(data)}"
        assert data[0]["id"] == 1

    def test_filter_users_by_name(self, api):
        """TC-U008: 通过 name 参数过滤用户"""
        response = api.get("/users", params={"name": "Leanne Graham"})

        assertions.assert_status_code(response, 200)
        data = response.json()
        assert len(data) >= 1, "应至少返回 1 条匹配记录"
        assert data[0]["name"] == "Leanne Graham"


# ============================================================
#  POST /users - 创建用户
# ============================================================

class TestCreateUser:
    """创建用户相关测试"""

    @pytest.mark.smoke
    def test_create_user(self, api, random_user_payload):
        """TC-U009: 创建新用户，验证返回 201 及数据正确"""
        response = api.post("/users", json=random_user_payload)

        assertions.assert_status_code(response, 201)

        data = response.json()
        assert "id" in data, "创建成功应返回 id"
        assert data["name"] == random_user_payload["name"]
        assert data["email"] == random_user_payload["email"]

    def test_create_user_returns_id(self, api, random_user_payload):
        """TC-U010: 验证创建用户后返回的 ID 为正整数"""
        response = api.post("/users", json=random_user_payload)

        data = response.json()
        assert isinstance(data["id"], int), "返回的 id 应为整数"
        assert data["id"] > 0, "返回的 id 应为正数"

    def test_create_user_with_minimal_fields(self, api):
        """TC-U011: 仅传必填字段创建用户"""
        minimal_payload = {
            "name": "Minimal User",
            "username": "minimal",
            "email": "minimal@test.com",
        }
        response = api.post("/users", json=minimal_payload)

        assertions.assert_status_code(response, 201)
        assert response.json()["name"] == "Minimal User"


# ============================================================
#  PUT /users - 更新用户
# ============================================================

class TestUpdateUser:
    """更新用户相关测试"""

    @pytest.mark.smoke
    def test_update_user(self, api, user_id, random_user_payload):
        """TC-U012: 更新用户信息，验证返回 200 及数据更新成功"""
        random_user_payload["name"] = "Updated Name"
        response = api.put(f"/users/{user_id}", json=random_user_payload)

        assertions.assert_status_code(response, 200)
        assertions.assert_json_value(response, "name", "Updated Name")

    def test_update_user_partial_fields(self, api, user_id):
        """TC-U013: 部分更新用户（PATCH）"""
        patch_data = {"name": "Patched Name"}
        response = api.patch(f"/users/{user_id}", json=patch_data)

        assertions.assert_status_code(response, 200)
        assert response.json()["name"] == "Patched Name"


# ============================================================
#  DELETE /users - 删除用户
# ============================================================

class TestDeleteUser:
    """删除用户相关测试"""

    @pytest.mark.smoke
    def test_delete_user(self, api, user_id):
        """TC-U014: 删除用户，验证返回 200"""
        response = api.delete(f"/users/{user_id}")

        assertions.assert_status_code(response, 200)

    def test_delete_user_response_structure(self, api, user_id):
        """TC-U015: 删除用户后验证响应结构"""
        response = api.delete(f"/users/{user_id}")

        assertions.assert_status_code(response, 200)
        data = response.json()
        # JSONPlaceholder 删除返回空对象
        assert isinstance(data, dict), "删除响应应为字典类型"
