# AI Document Agent - 快速启动指南

## 🚀 5分钟快速体验

### 1. 安装依赖

```bash
# 进入项目目录
cd ai-document-agent

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置API Key

```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑 .env 文件，填入你的 OpenAI API Key
# OPENAI_API_KEY=sk-your-key-here
```

### 3. 启动服务

```bash
uvicorn backend.main:app --reload
```

### 4. 访问应用

打开浏览器访问：http://localhost:8000

你会看到一个漂亮的Web界面：
- 上传PDF/Word/TXT文档
- 针对文档内容提问
- 查看答案和来源引用

## 📸 效果展示

### Web界面
- 渐变紫色主题，现代化设计
- 两步操作：上传文档 → 提问
- 实时显示处理状态

### API文档
访问 http://localhost:8000/docs 查看自动生成的Swagger API文档

### 测试脚本
```bash
# 运行自动化测试
python test_api.py
```

## 🎯 核心功能演示

1. **文档上传**：支持PDF、Word、TXT三种格式
2. **智能切分**：自动将文档切分为适合检索的片段
3. **向量检索**：基于语义相似度检索相关内容
4. **智能问答**：结合检索内容和LLM生成答案
5. **来源追溯**：答案附带原文引用，可验证准确性

## 💡 技术亮点

- ✅ **LangChain集成**：使用最新的LangChain 0.1.x版本
- ✅ **RAG架构**：检索增强生成，减少幻觉
- ✅ **FastAPI**：异步高性能API框架
- ✅ **ChromaDB**：轻量级向量数据库
- ✅ **响应式设计**：美观的Web界面

## 🔧 自定义配置

编辑 `.env` 文件可以调整：
- LLM模型（默认gpt-3.5-turbo）
- Embedding模型（默认text-embedding-3-small）
- 文档切分参数（CHUNK_SIZE、CHUNK_OVERLAP）
- 向量数据库存储路径

## 📝 下一步

- 尝试上传不同类型的文档
- 测试各种类型的问题
- 查看API文档，了解如何集成到自己的应用
- 修改代码，添加更多功能

## 🐛 常见问题

**Q: 上传失败？**
A: 检查文件格式是否支持（PDF/Word/TXT），文件大小不要超过10MB

**Q: 提问没有回答？**
A: 确保已经成功上传文档，并检查OpenAI API Key是否正确配置

**Q: 如何更换LLM？**
A: 修改 `.env` 中的 `LLM_MODEL` 参数，或使用本地模型

## 📚 学习资源

- [LangChain官方文档](https://python.langchain.com/)
- [FastAPI官方文档](https://fastapi.tiangolo.com/)
- [ChromaDB文档](https://docs.trychroma.com/)

---

💬 有任何问题，欢迎提Issue或联系开发者！
