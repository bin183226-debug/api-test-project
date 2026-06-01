# 🧪 API Test Project

基于 **Pytest + Requests** 的接口自动化测试项目，测试对象为 [JSONPlaceholder](https://jsonplaceholder.typicode.com/) 公开 REST API。

## 📌 项目亮点

- 完整的接口测试覆盖：CRUD 操作、参数校验、异常场景
- 分层架构设计：配置层 / 工具层 / 用例层分离
- 数据驱动测试：通过 `@pytest.mark.parametrize` 实现多数据组合
- 自定义 Allure 报告：自动生成可视化测试报告
- Fixture 机制：统一的前置/后置管理
- 断言封装：可读性强的自定义断言工具

## 🏗️ 项目结构

```
api-test-project/
├── configs/
│   └── config.py              # 环境配置（base_url、超时等）
├── utils/
│   ├── api_client.py          # 请求封装（统一的 HTTP 客户端）
│   ├── assertions.py          # 自定义断言工具
│   └── logger.py              # 日志工具
├── tests/
│   ├── conftest.py            # 全局 fixture
│   ├── test_users/
│   │   ├── conftest.py        # users 模块 fixture
│   │   └── test_user_crud.py  # 用户 CRUD 接口测试
│   ├── test_posts/
│   │   ├── conftest.py
│   │   └── test_post_crud.py  # 文章 CRUD 接口测试
│   └── test_todos/
│       ├── conftest.py
│       └── test_todo_crud.py  # 待办 CRUD 接口测试
├── reports/                   # 测试报告输出目录
├── pytest.ini                 # Pytest 配置
├── requirements.txt           # 依赖
└── README.md
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行测试

```bash
# 运行全部测试
pytest

# 运行指定模块
pytest tests/test_users/

# 显示详细输出
pytest -v

# 运行指定标签
pytest -m smoke
pytest -m "not slow"
```

### 3. 生成 Allure 报告

```bash
# 运行测试并生成 allure 数据
pytest --alluredir=reports/allure-results

# 启动报告服务
allure serve reports/allure-results
```

## 📖 测试覆盖场景

### Users 模块
| 场景 | 方法 | 说明 |
|------|------|------|
| 获取用户列表 | GET | 验证返回结构、数量 |
| 获取单个用户 | GET | 验证字段完整性 |
| 获取不存在的用户 | GET | 验证 404 处理 |
| 创建用户 | POST | 验证创建成功及返回数据 |
| 更新用户 | PUT | 验证更新成功 |
| 删除用户 | DELETE | 验证删除成功 |

### Posts 模块
| 场景 | 方法 | 说明 |
|------|------|------|
| 获取文章列表 | GET | 验证分页、过滤 |
| 获取单个文章 | GET | 验证字段完整性 |
| 创建文章 | POST | 验证创建成功 |
| 更新文章 | PUT/PATCH | 验证更新成功 |
| 删除文章 | DELETE | 验证删除成功 |
| 获取文章评论 | GET | 验证关联查询 |

### Todos 模块
| 场景 | 方法 | 说明 |
|------|------|------|
| 获取待办列表 | GET | 验证返回结构 |
| 获取单个待办 | GET | 验证字段完整性 |
| 创建待办 | POST | 验证创建成功 |
| 数据驱动测试 | - | 多用户多状态组合测试 |

## 🛠️ 技术栈

- **Python 3.9+**
- **Pytest** - 测试框架
- **Requests** - HTTP 客户端
- **Allure-pytest** - 测试报告
- **JSONPlaceholder** - 被测 API（免费 REST API）

## 📝 License

MIT
