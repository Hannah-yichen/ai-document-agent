"""
文档加载器 - 支持PDF、Word、TXT格式
"""
from typing import List
import os
from langchain.schema import Document

from PyPDF2 import PdfReader
from docx import Document as DocxDocument
from langchain.text_splitter import RecursiveCharacterTextSplitter

from .config import CHUNK_SIZE, CHUNK_OVERLAP


class DocumentLoader:
    """文档加载和解析"""
    
    @staticmethod
    def load_pdf(file_path: str) -> str:
        """加载PDF文件"""
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    
    @staticmethod
    def load_docx(file_path: str) -> str:
        """加载Word文件"""
        doc = DocxDocument(file_path)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    
    @staticmethod
    def load_txt(file_path: str) -> str:
        """加载TXT文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    @classmethod
    def load_document(cls, file_path: str) -> str:
        """根据文件扩展名加载文档"""
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.pdf':
            return cls.load_pdf(file_path)
        elif ext == '.docx':
            return cls.load_docx(file_path)
        elif ext == '.txt':
            return cls.load_txt(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {ext}")
    
    @staticmethod
    def split_text(text: str) -> List[Document]:
        """将文本切分为文档块"""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", "。", ".", " ", ""]
        )
        
        chunks = text_splitter.split_text(text)
        documents = [Document(page_content=chunk, metadata={"source": "uploaded_document"}) 
                    for chunk in chunks]
        
        return documents
