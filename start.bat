@echo off
chcp 65001 >nul
title AI 文档智能助手 - 一键启动

echo ========================================
echo   AI 文档智能助手 - 一键启动程序
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到Python，请先安装Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/3] 正在安装必要的依赖包...
echo 这可能需要几分钟，请耐心等待...
pip install -q fastapi==0.109.0 uvicorn==0.27.0 python-multipart==0.0.6 langchain==0.1.4 langchain-community==0.0.16 langchain-openai==0.0.5 zhipuai==2.0.1 chromadb==0.4.22 pypdf2==3.0.1 python-docx==1.1.0 tiktoken==0.5.2 python-dotenv==1.0.0

if %errorlevel% neq 0 (
    echo [错误] 依赖安装失败，请检查网络连接
    pause
    exit /b 1
)

echo [2/3] 正在配置环境变量...
if not exist ".env" (
    echo 正在创建配置文件...
    (
        echo # 大模型配置
        echo LLM_PROVIDER=zhipu
        echo ZHIPUAI_API_KEY=c721eeeae4ff4f43a533b8c2ae2f3385.x7kZvwGmBamQAxY2
        echo ZHIPUAI_MODEL=glm-4-flash
        echo.
        echo # Embedding配置
        echo EMBEDDING_PROVIDER=zhipu
        echo.
        echo # 向量数据库配置
        echo CHROMA_PERSIST_DIRECTORY=./chroma_db
        echo.
        echo # 文档切分配置
        echo CHUNK_SIZE=1000
        echo CHUNK_OVERLAP=200
    ) > .env
    echo 配置文件已创建！
) else (
    echo 配置文件已存在，跳过...
)

echo [3/3] 正在启动服务...
echo.
echo ========================================
echo   服务启动成功！
echo   请在浏览器中访问：
echo   http://localhost:8000
echo.
echo   按 Ctrl+C 停止服务
echo ========================================
echo.

start http://localhost:8000
uvicorn backend.main:app --host 0.0.0.0 --port 8000

pause
