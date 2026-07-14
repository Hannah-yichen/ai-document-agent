#!/bin/bash

echo "========================================"
echo "  AI 文档智能助手 - 一键启动程序"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到Python3，请先安装Python 3.8+"
    echo "下载地址: https://www.python.org/downloads/"
    exit 1
fi

echo "[1/3] 正在安装必要的依赖包..."
echo "这可能需要几分钟，请耐心等待..."
pip3 install -q fastapi==0.109.0 uvicorn==0.27.0 python-multipart==0.0.6 langchain==0.1.4 langchain-community==0.0.16 langchain-openai==0.0.5 zhipuai==2.0.1 chromadb==0.4.22 pypdf2==3.0.1 python-docx==1.1.0 tiktoken==0.5.2 python-dotenv==1.0.0

if [ $? -ne 0 ]; then
    echo "[错误] 依赖安装失败，请检查网络连接"
    exit 1
fi

echo "[2/3] 正在配置环境变量..."
if [ ! -f ".env" ]; then
    echo "正在创建配置文件..."
    cat > .env << 'EOF'
# 大模型配置
LLM_PROVIDER=zhipu
ZHIPUAI_API_KEY=c721eeeae4ff4f43a533b8c2ae2f3385.x7kZvwGmBamQAxY2
ZHIPUAI_MODEL=glm-4-flash

# Embedding配置
EMBEDDING_PROVIDER=zhipu

# 向量数据库配置
CHROMA_PERSIST_DIRECTORY=./chroma_db

# 文档切分配置
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
EOF
    echo "配置文件已创建！"
else
    echo "配置文件已存在，跳过..."
fi

echo "[3/3] 正在启动服务..."
echo ""
echo "========================================"
echo "  服务启动成功！"
echo "  请在浏览器中访问："
echo "  http://localhost:8000"
echo ""
echo "  按 Ctrl+C 停止服务"
echo "========================================"
echo ""

# 尝试打开浏览器
if command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:8000
elif command -v open &> /dev/null; then
    open http://localhost:8000
fi

python3 -m uvicorn backend.main:app --host 0.0.0.0 --port 8000
