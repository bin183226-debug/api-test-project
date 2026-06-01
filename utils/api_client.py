"""
HTTP 请求封装
统一封装 GET/POST/PUT/PATCH/DELETE 请求，便于维护和扩展
"""

import requests
from configs.config import config
from utils.logger import logger


class APIClient:
    """统一的 API 请求客户端"""

    def __init__(self, base_url=None):
        self.base_url = base_url or config.BASE_URL
        self.session = requests.Session()
        self.session.headers.update(config.HEADERS)

    def get(self, endpoint, params=None, **kwargs):
        """发送 GET 请求"""
        return self._request("GET", endpoint, params=params, **kwargs)

    def post(self, endpoint, json=None, data=None, **kwargs):
        """发送 POST 请求"""
        return self._request("POST", endpoint, json=json, data=data, **kwargs)

    def put(self, endpoint, json=None, data=None, **kwargs):
        """发送 PUT 请求"""
        return self._request("PUT", endpoint, json=json, data=data, **kwargs)

    def patch(self, endpoint, json=None, data=None, **kwargs):
        """发送 PATCH 请求"""
        return self._request("PATCH", endpoint, json=json, data=data, **kwargs)

    def delete(self, endpoint, **kwargs):
        """发送 DELETE 请求"""
        return self._request("DELETE", endpoint, **kwargs)

    def _request(self, method, endpoint, **kwargs):
        """
        统一请求处理
        - 拼接完整 URL
        - 设置默认超时
        - 记录请求/响应日志
        - 返回 Response 对象
        """
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", config.TIMEOUT)

        logger.info(f"[{method}] {url}")
        if "json" in kwargs and kwargs["json"]:
            logger.info(f"Request Body: {kwargs['json']}")

        response = self.session.request(method, url, **kwargs)

        logger.info(f"Status: {response.status_code}")
        logger.debug(f"Response: {response.text[:500]}")

        return response
