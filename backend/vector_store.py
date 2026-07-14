"""
向量存储模块 - 使用ChromaDB存储和检索文档
支持多种Embedding：智谱AI、阿里通义、OpenAI
"""
from typing import List, Optional
from langchain.schema import Document
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import ZhipuAIEmbeddings, DashScopeEmbeddings
from langchain_openai import OpenAIEmbeddings

from .config import (
    EMBEDDING_PROVIDER,
    ZHIPUAI_API_KEY,
    DASHSCOPE_API_KEY,
    OPENAI_API_KEY,
    CHROMA_PERSIST_DIRECTORY
)


class VectorStore:
    """向量存储和检索"""
    
    def __init__(self):
        # 根据配置选择Embedding模型
        if EMBEDDING_PROVIDER == "zhipu":
            if not ZHIPUAI_API_KEY:
                raise ValueError("请配置 ZHIPUAI_API_KEY")
            self.embeddings = ZhipuAIEmbeddings(
                api_key=ZHIPUAI_API_KEY,
                model="embedding-2"
            )
        elif EMBEDDING_PROVIDER == "dashscope":
            if not DASHSCOPE_API_KEY:
                raise ValueError("请配置 DASHSCOPE_API_KEY")
            self.embeddings = DashScopeEmbeddings(
                dashscope_api_key=DASHSCOPE_API_KEY,
                model="text-embedding-v1"
            )
        elif EMBEDDING_PROVIDER == "openai":
            if not OPENAI_API_KEY:
                raise ValueError("请配置 OPENAI_API_KEY")
            self.embeddings = OpenAIEmbeddings(
                openai_api_key=OPENAI_API_KEY,
                model="text-embedding-3-small"
            )
        else:
            raise ValueError(f"不支持的Embedding提供商: {EMBEDDING_PROVIDER}")
        
        self.vectorstore: Optional[Chroma] = None
    
    def create_from_documents(self, documents: List[Document]) -> Chroma:
        """从文档创建向量存储"""
        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            persist_directory=CHROMA_PERSIST_DIRECTORY
        )
        self.vectorstore.persist()
        return self.vectorstore
    
    def load_existing(self) -> Optional[Chroma]:
        """加载已存在的向量存储"""
        try:
            self.vectorstore = Chroma(
                persist_directory=CHROMA_PERSIST_DIRECTORY,
                embedding_function=self.embeddings
            )
            return self.vectorstore
        except Exception as e:
            print(f"加载向量存储失败: {e}")
            return None
    
    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """相似度搜索"""
        if self.vectorstore is None:
            self.load_existing()
        
        if self.vectorstore is None:
            raise ValueError("向量存储未初始化，请先上传文档")
        
        return self.vectorstore.similarity_search(query, k=k)
    
    def clear(self):
        """清空向量存储"""
        import shutil
        import os
        
        if os.path.exists(CHROMA_PERSIST_DIRECTORY):
            shutil.rmtree(CHROMA_PERSIST_DIRECTORY)
        
        self.vectorstore = None
