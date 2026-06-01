"""
自定义断言工具
封装常用的断言逻辑，提升用例可读性和错误信息可追溯性
"""

import json


class ResponseAssertions:
    """响应断言工具类"""

    @staticmethod
    def assert_status_code(response, expected_code):
        """断言 HTTP 状态码"""
        actual = response.status_code
        assert actual == expected_code, (
            f"状态码不匹配: 期望 {expected_code}, 实际 {actual}\n"
            f"URL: {response.url}\n"
            f"Response: {response.text[:300]}"
        )

    @staticmethod
    def assert_json_key_exists(response, key):
        """断言 JSON 响应中包含指定 key"""
        data = response.json()
        assert key in data, (
            f"响应中缺少字段 '{key}'\n"
            f"实际字段: {list(data.keys())}"
        )

    @staticmethod
    def assert_json_keys_exist(response, keys: list):
        """断言 JSON 响应中包含多个 key"""
        data = response.json()
        for key in keys:
            assert key in data, (
                f"响应中缺少字段 '{key}'\n"
                f"实际字段: {list(data.keys())}"
            )

    @staticmethod
    def assert_json_value(response, key, expected_value):
        """断言 JSON 响应中指定 key 的值"""
        data = response.json()
        actual = data.get(key)
        assert actual == expected_value, (
            f"字段 '{key}' 值不匹配: 期望 '{expected_value}', 实际 '{actual}'"
        )

    @staticmethod
    def assert_response_is_list(response, min_length=None):
        """断言响应是列表类型，可选最小长度"""
        data = response.json()
        assert isinstance(data, list), f"响应不是列表类型，实际类型: {type(data)}"
        if min_length is not None:
            assert len(data) >= min_length, (
                f"列表长度不足: 期望 >= {min_length}, 实际 {len(data)}"
            )

    @staticmethod
    def assert_response_time(response, max_seconds=2.0):
        """断言响应时间在可接受范围内"""
        elapsed = response.elapsed.total_seconds()
        assert elapsed < max_seconds, (
            f"响应时间过长: {elapsed:.2f}s > {max_seconds}s"
        )


# 全局断言实例，方便直接导入使用
assertions = ResponseAssertions()
