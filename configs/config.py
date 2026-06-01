"""
全局配置文件
管理不同环境的 API 地址、超时时间等配置
"""


class Config:
    """基础配置"""
    # API 基础地址（JSONPlaceholder 是免费的 Fake REST API）
    BASE_URL = "https://jsonplaceholder.typicode.com"

    # 请求超时时间（秒）
    TIMEOUT = 10

    # 默认请求头
    HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    # 已知的测试数据（JSONPlaceholder 预置数据）
    # 文档：https://jsonplaceholder.typicode.com/guide/
    TOTAL_USERS = 10
    TOTAL_POSTS = 100
    TOTAL_TODOS = 200
    TOTAL_COMMENTS = 500


class DevConfig(Config):
    """开发环境配置"""
    BASE_URL = "https://jsonplaceholder.typicode.com"


class StagingConfig(Config):
    """预发环境配置（示例）"""
    BASE_URL = "https://staging-api.example.com"


# 当前使用的配置
config = DevConfig()
