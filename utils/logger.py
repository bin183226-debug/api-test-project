"""
日志工具
统一的日志配置，支持控制台输出和文件记录
"""

import logging
import os
from datetime import datetime

# 确保日志目录存在
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports", "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# 日志文件名（按日期）
log_file = os.path.join(LOG_DIR, f"test_{datetime.now().strftime('%Y%m%d')}.log")

# 配置 logger
logger = logging.getLogger("api_test")
logger.setLevel(logging.DEBUG)

# 控制台 handler（INFO 级别）
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_fmt = logging.Formatter(
    "[%(asctime)s] %(levelname)-7s %(message)s",
    datefmt="%H:%M:%S"
)
console_handler.setFormatter(console_fmt)

# 文件 handler（DEBUG 级别）
file_handler = logging.FileHandler(log_file, encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_fmt = logging.Formatter(
    "[%(asctime)s] %(levelname)-7s [%(filename)s:%(lineno)d] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
file_handler.setFormatter(file_fmt)

# 添加 handler
logger.addHandler(console_handler)
logger.addHandler(file_handler)
