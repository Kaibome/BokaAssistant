<!-- c247b6be-4fad-4dd7-90d7-0776fe7dcb92 -->
---
todos:
  - id: "setup-env-deps"
    content: "创建基础目录结构、requirements.txt 和 README，并配置 FastAPI 启动入口"
    status: pending
  - id: "implement-llm-client-agents-router"
    content: "实现 DeepSeek LLM 客户端、BaseAgent 及三个 Agent、路由决策逻辑"
    status: pending
  - id: "implement-fastapi-endpoints"
    content: "实现 /chat 及预留子 Agent 接口的 FastAPI 路由"
    status: pending
  - id: "add-repo-placeholders"
    content: "添加 MySQL 与 Milvus 的 repository 占位接口"
    status: pending
  - id: "write-tests-and-coverage"
    content: "为路由、Agent 和 LLM 客户端编写 pytest 测试并确保核心函数覆盖率>80%"
    status: pending
isProject: false
---
### 总体目标
在 `D:\WorkSpace\BokaAssistant` 下搭建一个 Python 多 Agent 后端 Demo：
- 使用 FastAPI 提供 HTTP 接口
- 主 Agent 负责闲聊和路由
- 法律 Agent 与 城市打卡/美食 Agent 作为子 Agent
- 对接 DeepSeek API（使用你提供的 API key，放在配置中）
- 预留 MySQL / Milvus 配置与接口占位，不实际连接
- 为核心函数编写测试，使核心逻辑函数覆盖率 > 80%

### 项目结构规划
- `app/`
  - `__init__.py`
  - `main.py`：FastAPI 入口，启动应用与路由
  - `config.py`：配置管理（DeepSeek API Key、模型名、数据库配置占位）
  - `models/`
    - `__init__.py`
    - `schemas.py`：Pydantic 请求/响应模型
  - `services/`
    - `__init__.py`
    - `llm_client.py`：与 DeepSeek API 交互的封装
    - `router.py`：主 Agent 的路由决策逻辑
    - `agents/`
      - `__init__.py`
      - `base.py`：通用 Agent 抽象基类
      - `main_agent.py`：主 Agent 实现
      - `legal_agent.py`：法律 Agent 实现（目前基于提示词，未来可扩展 RAG）
      - `travel_agent.py`：城市景点/美食 Agent 实现
  - `repositories/`（预留）
    - `__init__.py`
    - `mysql_repo.py`：MySQL 访问接口占位（函数签名、未实现体或简单 stub）
    - `milvus_repo.py`：Milvus 访问接口占位
- `tests/`
  - `__init__.py`
  - `test_router.py`：主 Agent 路由逻辑单测
  - `test_agents.py`：各个 Agent 的行为单测（mock 掉 LLM 调用）
  - `test_llm_client.py`：LLM 客户端封装测试（使用 httpx / requests mock）
- `requirements.txt`：基础依赖
- `README.md`：启动说明和接口简述

### 详细步骤

#### 1. 基础环境和依赖
- **依赖选择**：
  - FastAPI（Web 框架）
  - Uvicorn（开发环境运行）
  - httpx 或 requests（调用 DeepSeek API）
  - pydantic（FastAPI 已自带，用于数据模型）
  - pytest + pytest-cov（测试与覆盖率）
- **编写 `requirements.txt`**：列出上述依赖，版本选择稳定常用版本。
- **在 `README.md` 中说明**：
  - 如何创建虚拟环境
  - 如何安装依赖
  - 如何运行服务（`uvicorn app.main:app --reload`）
  - 如何运行测试与生成覆盖率报告（`pytest --cov=app`）。

#### 2. 配置管理
- 在 `config.py` 中：
  - 定义 `Settings` 类，包含：
    - `deepseek_api_key`（从环境变量读取，代码中允许用默认占位，文档提示用户替换）
    - `deepseek_api_base`、`deepseek_model` 等
    - MySQL / Milvus 的 `host`、`port`、`user`、`password`、`db` 等占位字段
  - 使用 `pydantic.BaseSettings` 方便后续环境切换。
- 在 `main.py` 中实例化 `Settings` 并注入到依赖中，供服务层使用。

#### 3. LLM 客户端封装（对接 DeepSeek）
- 在 `services/llm_client.py` 中：
  - 定义 `LLMClient` 类，构造时接收 `Settings`。
  - 提供核心方法 `async def chat(self, messages: list[dict]) -> str`：
    - 封装调用 DeepSeek 对话 API 的 HTTP 请求（URL、headers、body）
    - 处理基本错误和超时，返回模型回答字符串
  - 后续所有 Agent 都通过该客户端与 LLM 交互，便于统一管理和 mock。

#### 4. Agent 抽象与实现
- `agents/base.py`：
  - 定义抽象基类 `BaseAgent`：
    - 属性：`name`、`description`、`llm_client`
    - 抽象方法：`async def handle(self, query: str, context: dict | None = None) -> str`
- `agents/legal_agent.py`：
  - 实现 `LegalAgent(BaseAgent)`：
    - 在 `handle` 中构造带法律专家身份的 system prompt，提醒模型不是法律顾问、仅供参考
    - 拼装 messages 调用 `llm_client.chat`
- `agents/travel_agent.py`：
  - 实现 `TravelAgent(BaseAgent)`：
    - 在 `handle` 中根据城市名生成景点和美食推荐
    - 要求模型给出简短列表格式便于前端展示
- `agents/main_agent.py`：
  - 实现 `MainAgent(BaseAgent)`：
    - 注入其他两个子 Agent 的引用
    - 根据用户问题内容（例如包含“法律”“合同”“诉讼”等关键词；包含“某某城市”“景点”“美食”“旅游”等关键词）决定：
      - 直接闲聊（调用自身的闲聊 prompt）
      - 调用 `LegalAgent`
      - 调用 `TravelAgent`

#### 5. 路由决策服务
- 在 `services/router.py` 中：
  - 定义一个纯函数或小类，如 `route_agent(query: str) -> str`：
    - 输出目标 Agent 标识：`"main" | "legal" | "travel"`
    - 使用简单的关键词规则实现（后续可换成更复杂的分类模型）
  - 该函数将被 `MainAgent` 调用，也将是测试覆盖的重点之一。

#### 6. FastAPI 应用与接口设计
- 在 `main.py` 中：
  - 创建 `FastAPI` 实例
  - 定义全局单例：`Settings`、`LLMClient`、三个 Agent
  - 定义 Pydantic 模型（也可放到 `models/schemas.py`）：
    - `ChatRequest`：`query: str`、`city: Optional[str]`（备用）
    - `ChatResponse`：`answer: str`、`agent: str`
  - 暴露基础接口（全部返回 JSON）：
    - `POST /chat`：
      - 请求体为 `ChatRequest`
      - 调用 `MainAgent.handle`，由其自动路由
      - 响应包含回答文本和实际使用的 agent 标识
    - 预留专用接口（可先简单实现或仅返回 NotImplemented）：
      - `POST /chat/legal`
      - `POST /chat/travel`
  - 打开自动文档 `/docs` 方便手动测试。

#### 7. 数据库与向量库占位
- 在 `repositories/mysql_repo.py` 中：
  - 设计接口函数，如 `get_user_by_id(user_id: int)`、`save_chat_history(...)` 等，但内部仅抛出 `NotImplementedError` 或返回假数据
  - 这样方便后续替换为真实实现
- 在 `repositories/milvus_repo.py` 中：
  - 设计接口，如 `search_similar_knowledge(query: str)` 等，先返回空列表或假数据
- 在 Agent 或服务层中谨慎调用这些函数（可只在注释中说明未来会用，当前版本不调用，以避免无用依赖）。

#### 8. 测试设计与覆盖率
- 使用 `pytest` 与 `pytest-cov`：
  - 在 `test_router.py` 中：
    - 针对多种 query 文本测试 `route_agent`：
      - 法律相关关键词
      - 旅游/美食相关关键词
      - 普通闲聊
  - 在 `test_agents.py` 中：
    - 使用 fake / mock `LLMClient`（返回固定文本）
    - 测试 `LegalAgent.handle` 与 `TravelAgent.handle` 的：
      - 是否构造了正确的 prompt 结构（通过传入的 messages 断言或者检查调用参数）
      - 是否返回预期的包装结果
    - 测试 `MainAgent.handle`：
      - 对不同输入是否调用了正确的子 Agent 或自身
  - 在 `test_llm_client.py` 中：
    - 使用 HTTP mocking（如 httpx 的 `MockTransport` 或 monkeypatch）
    - 模拟 DeepSeek 正常返回与错误返回
- 通过选择核心逻辑函数（`route_agent`、各 `handle` 方法、`LLMClient.chat`）作为测试目标，实现 >80% 的函数级覆盖率。

#### 9. 运行和验证
- 完成代码后：
  - 运行 `pytest --cov=app`，确认核心逻辑函数覆盖率达标
  - 启动 FastAPI：`uvicorn app.main:app --reload`
  - 打开 `/docs`，用以下示例请求验证：
    - 闲聊：`"今天天气不错，陪我聊聊天"`
    - 法律：`"我想咨询一下劳动合同解除的问题"`
    - 旅游：`"去成都旅游有哪些必打卡的景点和美食？"`
  - 确认返回的 `agent` 字段符合预期。

### 后续可扩展方向（本次不实现，仅在结构中预留）
- 将法律/旅游 Agent 接入 MySQL/Milvus 做 RAG 检索
- 增加用户会话管理与历史记忆
- 增加前端 Web 页面或桌面端，调用现有 HTTP 接口
- 增加更多领域 Agent（如编程助手、理财助手等），复用相同架构。