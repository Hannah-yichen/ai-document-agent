"""
配置文件 - 从环境变量读取配置
支持多种国产大模型：智谱AI、阿里通义、月之暗面Kimi
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================
# 大模型配置
# ============================================
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "zhipu")  # zhipu/dashscope/moonshot/openai

# 智谱AI配置
ZHIPUAI_API_KEY = os.getenv("ZHIPUAI_API_KEY")
ZHIPUAI_MODEL = os.getenv("ZHIPUAI_MODEL", "glm-4-flash")

# 阿里通义千问配置
DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")
DASHSCOPE_MODEL = os.getenv("DASHSCOPE_MODEL", "qwen-turbo")

# 月之暗面Kimi配置
MOONSHOT_API_KEY = os.getenv("MOONSHOT_API_KEY")
MOONSHOT_MODEL = os.getenv("MOONSHOT_MODEL", "moonshot-v1-8k")

# OpenAI配置（备用）
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

# ============================================
# Embedding配置
# ============================================
EMBEDDING_PROVIDER = os.getenv("EMBEDDING_PROVIDER", "zhipu")  # zhipu/dashscope/openai

# ============================================
# 向量数据库配置
# ============================================
CHROMA_PERSIST_DIRECTORY = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")

# ============================================
# 文档切分配置
# ============================================
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))

# 上传目录
UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
