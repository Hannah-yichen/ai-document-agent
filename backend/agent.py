"""
Agent核心逻辑 - 基于LangChain的RAG问答系统
支持多种国产大模型：智谱AI、阿里通义、月之暗面Kimi
"""
from typing import List, Dict, Any
from langchain.schema import Document
from langchain_community.chat_models import ChatZhipuAI, ChatTongyi
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

from .config import (
    LLM_PROVIDER,
    ZHIPUAI_API_KEY, ZHIPUAI_MODEL,
    DASHSCOPE_API_KEY, DASHSCOPE_MODEL,
    MOONSHOT_API_KEY, MOONSHOT_MODEL,
    OPENAI_API_KEY, OPENAI_MODEL
)
from .vector_store import VectorStore


class DocumentAgent:
    """文档问答Agent"""
    
    def __init__(self):
        self.vector_store = VectorStore()
        
        # 根据配置选择LLM
        if LLM_PROVIDER == "zhipu":
            if not ZHIPUAI_API_KEY:
                raise ValueError("请配置 ZHIPUAI_API_KEY")
            self.llm = ChatZhipuAI(
                api_key=ZHIPUAI_API_KEY,
                model=ZHIPUAI_MODEL,
                temperature=0
            )
        elif LLM_PROVIDER == "dashscope":
            if not DASHSCOPE_API_KEY:
                raise ValueError("请配置 DASHSCOPE_API_KEY")
            self.llm = ChatTongyi(
                dashscope_api_key=DASHSCOPE_API_KEY,
                model=DASHSCOPE_MODEL,
                temperature=0
            )
        elif LLM_PROVIDER == "moonshot":
            if not MOONSHOT_API_KEY:
                raise ValueError("请配置 MOONSHOT_API_KEY")
            self.llm = ChatOpenAI(
                openai_api_key=MOONSHOT_API_KEY,
                openai_api_base="https://api.moonshot.cn/v1",
                model=MOONSHOT_MODEL,
                temperature=0
            )
        elif LLM_PROVIDER == "openai":
            if not OPENAI_API_KEY:
                raise ValueError("请配置 OPENAI_API_KEY")
            self.llm = ChatOpenAI(
                openai_api_key=OPENAI_API_KEY,
                model=OPENAI_MODEL,
                temperature=0
            )
        else:
            raise ValueError(f"不支持的LLM提供商: {LLM_PROVIDER}")
        
        # 自定义Prompt
        self.prompt_template = PromptTemplate(
            template="""你是一个专业的文档问答助手。请根据以下检索到的文档内容回答用户的问题。

如果文档中没有相关信息，请明确说明"根据提供的文档，我无法找到相关信息"，不要编造答案。

检索到的文档内容：
{context}

用户问题：{question}

请用中文回答，并在回答末尾标注信息来源的文档片段编号。""",
            input_variables=["context", "question"]
        )
    
    def process_documents(self, documents: List[Document]):
        """处理文档：向量化并存储"""
        self.vector_store.create_from_documents(documents)
    
    def ask(self, question: str, k: int = 4) -> Dict[str, Any]:
        """
        提问并获取答案
        
        Args:
            question: 用户问题
            k: 检索的文档块数量
        
        Returns:
            包含答案和来源的字典
        """
        # 相似度检索
        relevant_docs = self.vector_store.similarity_search(question, k=k)
        
        if not relevant_docs:
            return {
                "answer": "没有找到相关文档，请先上传文档。",
                "sources": []
            }
        
        # 构建上下文
        context = "\n\n".join([f"[{i+1}] {doc.page_content}" 
                              for i, doc in enumerate(relevant_docs)])
        
        # 构建prompt
        prompt = self.prompt_template.format(
            context=context,
            question=question
        )
        
        # 调用LLM生成答案
        response = self.llm.invoke(prompt)
        
        # 构建来源信息
        sources = []
        for i, doc in enumerate(relevant_docs):
            sources.append({
                "index": i + 1,
                "content": doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content,
                "metadata": doc.metadata
            })
        
        return {
            "answer": response.content,
            "sources": sources
        }
    
    def clear(self):
        """清空所有文档和向量数据"""
        self.vector_store.clear()
