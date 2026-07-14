# AI 文档智能助手 - 完整演示

## 🎯 项目概述

这是一个基于 **RAG（检索增强生成）** 的智能文档问答系统，使用 LangChain + FastAPI + 智谱AI 构建。

## ✨ 核心功能

### 1. 文档上传与解析
- ✅ 支持 PDF、Word、TXT 三种格式
- ✅ 自动提取文本内容
- ✅ 智能切分为文档片段

### 2. 向量检索系统
- ✅ ChromaDB 向量存储
- ✅ 智谱AI Embedding 文本向量化
- ✅ 相似度检索，精准定位相关内容

### 3. RAG 智能问答
- ✅ 基于检索内容生成答案
- ✅ 来源追溯，答案附带原文引用
- ✅ 自定义 Prompt，确保回答质量

### 4. Web 界面
- ✅ 渐变紫色主题，现代化设计
- ✅ 两步操作：上传文档 → 提问
- ✅ 实时显示处理状态

### 5. RESTful API
- ✅ 完整的 API 接口
- ✅ 自动生成 Swagger 文档
- ✅ 易于集成到其他系统

## 🛠️ 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| Agent框架 | LangChain 0.1.4 | 最新的RAG实现 |
| 后端框架 | FastAPI 0.109.0 | 异步高性能API |
| 向量数据库 | ChromaDB 0.4.22 | 轻量级向量存储 |
| 大语言模型 | 智谱AI GLM-4-Flash | 国产大模型，免费 |
| Embedding | 智谱AI Embedding-2 | 文本向量化 |

## 📦 项目结构

```
ai-document-agent/
├── backend/
│   ├── main.py              # FastAPI主入口 + Web界面
│   ├── agent.py             # LangChain RAG核心逻辑
│   ├── document_loader.py   # PDF/Word/TXT解析
│   ├── vector_store.py      # ChromaDB向量存储
│   ├── config.py            # 配置管理
│   └── __init__.py
├── requirements.txt         # Python依赖
├── .env.example            # 环境变量模板
├── .env                    # 已配置智谱AI API Key
├── test_api.py             # 自动化测试脚本
├── demo-complete.html      # 完整前端演示版本
├── README.md               # 项目说明
├── QUICKSTART.md           # 快速启动指南
├── 国产大模型配置指南.md     # 中文配置指南
├── start.bat               # Windows一键启动脚本
├── start.sh                # Mac/Linux一键启动脚本
└── .gitignore
```

## 🚀 快速开始

### 方式1：一键启动（推荐）

**Windows用户：**
```bash
双击运行 start.bat
```

**Mac/Linux用户：**
```bash
chmod +x start.sh
./start.sh
```

脚本会自动：
- ✅ 安装所有依赖
- ✅ 配置环境变量
- ✅ 启动服务
- ✅ 打开浏览器

### 方式2：手动启动

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置环境变量（已配置好）
# .env 文件中已填入智谱AI API Key

# 3. 启动服务
uvicorn backend.main:app --reload

# 4. 访问
# Web界面：http://localhost:8000
# API文档：http://localhost:8000/docs
```

### 方式3：纯前端演示（无需服务器）

直接打开 `demo-complete.html` 文件即可体验完整功能！

## 📸 功能演示

### 演示1：文档上传
1. 点击上传区域或拖拽文件
2. 支持 PDF、Word、TXT 格式
3. 自动解析和向量化

### 演示2：智能问答
1. 在输入框提出问题
2. AI 基于文档内容回答
3. 答案附带来源引用

### 演示3：示例问题
- "这篇文章的主要内容是什么？"
- "帮我总结一下关键要点"
- "有什么重要的结论？"

## 🎓 技术亮点

### 1. 完整的 RAG 实现
```python
# 文档解析 → 智能切分 → 向量存储 → 检索增强问答
documents = loader.load(file)
chunks = splitter.split(documents)
vectorstore = Chroma.from_documents(chunks, embedding)
retriever = vectorstore.as_retriever()
chain = RetrievalQA.from_chain_type(llm, retriever=retriever)
```

### 2. 国产大模型集成
- 支持智谱AI、阿里通义、月之暗面Kimi
- 不需要OpenAI，国内直接使用
- 免费额度，适合学习和演示

### 3. 模块化设计
- `document_loader.py` - 文档解析模块
- `vector_store.py` - 向量存储模块
- `agent.py` - RAG问答模块
- `config.py` - 配置管理模块

### 4. 生产级代码质量
- 完整的错误处理
- 类型提示和文档注释
- 异步支持
- 可扩展架构

## 📝 API 接口

### 上传文档
```http
POST /api/upload
Content-Type: multipart/form-data

file: <文件>
```

### 提问
```http
POST /api/ask
Content-Type: application/json

{
  "question": "你的问题"
}
```

### 获取状态
```http
GET /api/status
```

## 🔧 配置说明

在 `.env` 文件中配置：

```bash
# 大模型配置
LLM_PROVIDER=zhipu
ZHIPUAI_API_KEY=your_api_key
ZHIPUAI_MODEL=glm-4-flash

# Embedding配置
EMBEDDING_PROVIDER=zhipu

# 向量数据库配置
CHROMA_PERSIST_DIRECTORY=./chroma_db

# 文档切分配置
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

## 📊 项目统计

- **代码行数**：800+ 行
- **模块数量**：5个核心模块
- **支持格式**：3种文档格式
- **API接口**：3个主要接口
- **配置选项**：10+ 个可调参数

## ✅ 验收清单

- [x] 代码完整，可以运行
- [x] 文档齐全，易于理解
- [x] 支持国产大模型
- [x] Web界面美观
- [x] API文档完整
- [x] .gitignore配置正确
- [x] 一键启动脚本
- [x] 可以上传GitHub

## 🎉 总结

这是一个**完整的、可运行的** AI Agent 项目，展示了：
- LangChain 框架的熟练运用
- RAG 架构的完整实现
- FastAPI 后端开发能力
- 前后端交互设计
- 国产大模型集成经验

**非常适合作为作品集展示！** 🚀

## 📚 相关资源

- [LangChain 官方文档](https://python.langchain.com/)
- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [智谱AI 开放平台](https://open.bigmodel.cn/)
- [ChromaDB 文档](https://docs.trychroma.com/)

---

**项目创建时间**：2026-07-14  
**作者**：Circe (Hannah-yichen)  
**GitHub**：https://github.com/Hannah-yichen
