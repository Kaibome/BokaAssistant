# BokaAssistant Multi-Agent Backend Demo

基于 **FastAPI** 和 **DeepSeek API** 的多 Agent 个人助手后端 Demo。

当前功能：
- 主 Agent：闲聊与请求路由
- 法律 Agent：基础法律问题咨询（仅供参考，不构成专业建议）
- 旅行 Agent：根据城市推荐必打卡景点与美食

## 环境准备

### 1. 创建虚拟环境（可选，推荐）

```bash
cd D:\WorkSpace\BokaAssistant
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 DeepSeek API Key

推荐使用环境变量：

```bash
$env:DEEPSEEK_API_KEY="sk-xxxx"
```

本 Demo 中会有默认值占位，你可以直接在本地开发环境中替换为自己的 key。

## 启动服务

```bash
uvicorn app.main:app --reload
```

启动后访问：
- 接口文档：`http://127.0.0.1:8000/docs`

## 运行测试与覆盖率报告

```bash
pytest --cov=app
```

测试会覆盖：
- 路由决策逻辑
- 各个 Agent 的核心处理函数
- 与 DeepSeek API 通信的 LLM 客户端（使用 mock）

