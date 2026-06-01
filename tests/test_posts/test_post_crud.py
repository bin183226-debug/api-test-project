"""
Posts 模块 - CRUD 接口测试
测试 JSONPlaceholder /posts 接口的各种场景
"""

import pytest
from configs.config import config
from utils.assertions import assertions


# ============================================================
#  GET /posts - 获取文章列表
# ============================================================

class TestGetPosts:
    """获取文章列表相关测试"""

    @pytest.mark.smoke
    def test_get_all_posts(self, api):
        """TC-P001: 获取全部文章列表"""
        response = api.get("/posts")

        assertions.assert_status_code(response, 200)
        assertions.assert_response_is_list(response, min_length=1)
        assertions.assert_response_time(response, max_seconds=3.0)

        data = response.json()
        assert len(data) == config.TOTAL_POSTS, (
            f"文章数量不匹配: 期望 {config.TOTAL_POSTS}, 实际 {len(data)}"
        )

    @pytest.mark.smoke
    def test_get_post_by_id(self, api, post_id):
        """TC-P002: 根据 ID 获取单个文章"""
        response = api.get(f"/posts/{post_id}")

        assertions.assert_status_code(response, 200)
        assertions.assert_json_keys_exist(response, ["id", "title", "body", "userId"])
        assertions.assert_json_value(response, "id", post_id)

    def test_get_nonexistent_post(self, api, invalid_post_id):
        """TC-P003: 获取不存在的文章，验证返回 404"""
        response = api.get(f"/posts/{invalid_post_id}")

        assertions.assert_status_code(response, 404)

    def test_get_post_fields_type(self, api, post_id):
        """TC-P004: 验证文章字段数据类型"""
        response = api.get(f"/posts/{post_id}")
        data = response.json()

        assert isinstance(data["id"], int), "id 应为整数"
        assert isinstance(data["title"], str), "title 应为字符串"
        assert isinstance(data["body"], str), "body 应为字符串"
        assert isinstance(data["userId"], int), "userId 应为整数"
        assert len(data["title"]) > 0, "title 不应为空"
        assert len(data["body"]) > 0, "body 不应为空"

    @pytest.mark.parametrize("post_id", [1, 50, 100])
    def test_get_post_boundary_ids(self, api, post_id):
        """TC-P005: 边界值测试 - 首条、中间、末尾文章"""
        response = api.get(f"/posts/{post_id}")

        assertions.assert_status_code(response, 200)
        assertions.assert_json_value(response, "id", post_id)


# ============================================================
#  GET /posts?userId=x - 按用户过滤文章
# ============================================================

class TestFilterPosts:
    """文章过滤测试"""

    @pytest.mark.parametrize("user_id", [1, 3, 5])
    def test_filter_posts_by_user_id(self, api, user_id):
        """TC-P006: 按 userId 过滤文章"""
        response = api.get("/posts", params={"userId": user_id})

        assertions.assert_status_code(response, 200)
        data = response.json()

        assert len(data) > 0, f"用户 {user_id} 应有文章"
        for post in data:
            assert post["userId"] == user_id, (
                f"文章 userId 不匹配: 期望 {user_id}, 实际 {post['userId']}"
            )

    def test_filter_posts_by_nonexistent_user(self, api):
        """TC-P007: 按不存在的 userId 过滤，应返回空列表"""
        response = api.get("/posts", params={"userId": 9999})

        assertions.assert_status_code(response, 200)
        data = response.json()
        assert len(data) == 0, "不存在的用户应返回空列表"


# ============================================================
#  GET /posts/{id}/comments - 获取文章评论
# ============================================================

class TestPostComments:
    """文章评论相关测试"""

    @pytest.mark.smoke
    def test_get_comments_by_post_id(self, api, post_id):
        """TC-P008: 获取指定文章的评论列表"""
        response = api.get(f"/posts/{post_id}/comments")

        assertions.assert_status_code(response, 200)
        assertions.assert_response_is_list(response, min_length=1)

        data = response.json()
        for comment in data:
            assert comment["postId"] == post_id, (
                f"评论 postId 不匹配: 期望 {post_id}, 实际 {comment['postId']}"
            )
            assertions.assert_json_keys_exist(
                # 每条评论应包含以下字段
                type("FakeResponse", (), {
                    "json": lambda self=None: comment,
                    "headers": {}
                })(),
                ["id", "name", "email", "body"]
            )

    def test_get_comments_for_each_post(self, api):
        """TC-P009: 验证评论接口返回字段完整性（抽查前3篇）"""
        for post_id in [1, 2, 3]:
            response = api.get(f"/posts/{post_id}/comments")
            data = response.json()

            assert len(data) > 0, f"文章 {post_id} 应有评论"
            for comment in data:
                assert "id" in comment
                assert "email" in comment
                assert "@" in comment["email"]


# ============================================================
#  POST /posts - 创建文章
# ============================================================

class TestCreatePost:
    """创建文章相关测试"""

    @pytest.mark.smoke
    def test_create_post(self, api, new_post_payload):
        """TC-P010: 创建新文章"""
        response = api.post("/posts", json=new_post_payload)

        assertions.assert_status_code(response, 201)

        data = response.json()
        assert "id" in data, "创建成功应返回 id"
        assert data["title"] == new_post_payload["title"]
        assert data["body"] == new_post_payload["body"]
        assert data["userId"] == new_post_payload["userId"]

    def test_create_post_returns_id(self, api, new_post_payload):
        """TC-P011: 验证创建文章返回的 ID"""
        response = api.post("/posts", json=new_post_payload)

        data = response.json()
        assert isinstance(data["id"], int)
        assert data["id"] > 0


# ============================================================
#  PUT/PATCH /posts - 更新文章
# ============================================================

class TestUpdatePost:
    """更新文章相关测试"""

    @pytest.mark.smoke
    def test_update_post_put(self, api, post_id, update_post_payload):
        """TC-P012: PUT 更新文章（全量替换）"""
        response = api.put(f"/posts/{post_id}", json=update_post_payload)

        assertions.assert_status_code(response, 200)
        assertions.assert_json_value(response, "title", update_post_payload["title"])
        assertions.assert_json_value(response, "body", update_post_payload["body"])

    def test_update_post_patch(self, api, post_id):
        """TC-P013: PATCH 更新文章（部分更新）"""
        patch_data = {"title": "Patched Title Only"}
        response = api.patch(f"/posts/{post_id}", json=patch_data)

        assertions.assert_status_code(response, 200)
        assert response.json()["title"] == "Patched Title Only"


# ============================================================
#  DELETE /posts - 删除文章
# ============================================================

class TestDeletePost:
    """删除文章相关测试"""

    @pytest.mark.smoke
    def test_delete_post(self, api, post_id):
        """TC-P014: 删除文章"""
        response = api.delete(f"/posts/{post_id}")

        assertions.assert_status_code(response, 200)

    def test_delete_post_response(self, api, post_id):
        """TC-P015: 删除文章后验证响应"""
        response = api.delete(f"/posts/{post_id}")

        assertions.assert_status_code(response, 200)
        assert isinstance(response.json(), dict)
