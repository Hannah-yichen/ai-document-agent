"""
FastAPI主入口 - 提供RESTful API
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
import os
import shutil

from .config import UPLOAD_DIR
from .document_loader import DocumentLoader
from .agent import DocumentAgent

app = FastAPI(
    title="AI Document Agent",
    description="智能文档问答助手 - 基于LangChain + FastAPI",
    version="1.0.0"
)

# 初始化Agent
agent = DocumentAgent()


# 数据模型
class Question(BaseModel):
    question: str


class Answer(BaseModel):
    answer: str
    sources: List[dict]


class UploadResponse(BaseModel):
    message: str
    filename: str
    chunks_count: int


@app.get("/", response_class=HTMLResponse)
async def root():
    """Web界面"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>AI Document Agent - 智能文档问答助手</title>
        <style>
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                max-width: 900px; 
                margin: 50px auto; 
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }
            .container {
                background: white;
                border-radius: 15px;
                padding: 40px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            }
            h1 { 
                color: #667eea;
                text-align: center;
                margin-bottom: 10px;
            }
            .subtitle {
                text-align: center;
                color: #666;
                margin-bottom: 30px;
            }
            .upload-section, .ask-section {
                margin: 30px 0;
                padding: 25px;
                border: 2px dashed #667eea;
                border-radius: 10px;
                background: #f8f9ff;
            }
            input[type="file"] {
                margin: 10px 0;
            }
            button {
                background: #667eea;
                color: white;
                border: none;
                padding: 12px 30px;
                border-radius: 8px;
                cursor: pointer;
                font-size: 16px;
                transition: all 0.3s;
            }
            button:hover {
                background: #764ba2;
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
            }
            input[type="text"] {
                width: 100%;
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 16px;
                margin: 10px 0;
            }
            input[type="text"]:focus {
                outline: none;
                border-color: #667eea;
            }
            .result {
                margin-top: 20px;
                padding: 20px;
                background: #f0f4ff;
                border-radius: 8px;
                border-left: 4px solid #667eea;
            }
            .sources {
                margin-top: 15px;
                padding: 15px;
                background: #fff;
                border-radius: 5px;
                font-size: 14px;
            }
            .source-item {
                margin: 10px 0;
                padding: 10px;
                background: #f8f9ff;
                border-radius: 5px;
            }
            .loading {
                text-align: center;
                color: #667eea;
                font-style: italic;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 AI Document Agent</h1>
            <p class="subtitle">智能文档问答助手 - 上传文档，即可提问</p>
            
            <div class="upload-section">
                <h2>📄 第一步：上传文档</h2>
                <p>支持 PDF、Word、TXT 格式</p>
                <input type="file" id="fileInput" accept=".pdf,.docx,.txt">
                <br>
                <button onclick="uploadFile()">上传文档</button>
                <div id="uploadResult"></div>
            </div>
            
            <div class="ask-section">
                <h2>💬 第二步：提问</h2>
                <input type="text" id="questionInput" placeholder="输入你的问题...">
                <br>
                <button onclick="askQuestion()">提问</button>
                <div id="answerResult"></div>
            </div>
        </div>

        <script>
            async function uploadFile() {
                const fileInput = document.getElementById('fileInput');
                const resultDiv = document.getElementById('uploadResult');
                
                if (!fileInput.files.length) {
                    alert('请先选择文件');
                    return;
                }
                
                const formData = new FormData();
                formData.append('file', fileInput.files[0]);
                
                resultDiv.innerHTML = '<div class="loading">正在上传和处理文档...</div>';
                
                try {
                    const response = await fetch('/upload', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const data = await response.json();
                    
                    if (response.ok) {
                        resultDiv.innerHTML = `
                            <div class="result">
                                ✅ ${data.message}<br>
                                📊 文档已切分为 ${data.chunks_count} 个片段
                            </div>
                        `;
                    } else {
                        resultDiv.innerHTML = `<div class="result">❌ 上传失败: ${data.detail}</div>`;
                    }
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result">❌ 错误: ${error.message}</div>`;
                }
            }
            
            async function askQuestion() {
                const questionInput = document.getElementById('questionInput');
                const resultDiv = document.getElementById('answerResult');
                const question = questionInput.value.trim();
                
                if (!question) {
                    alert('请输入问题');
                    return;
                }
                
                resultDiv.innerHTML = '<div class="loading">正在思考中...</div>';
                
                try {
                    const response = await fetch('/ask', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({ question })
                    });
                    
                    const data = await response.json();
                    
                    if (response.ok) {
                        let sourcesHtml = '';
                        if (data.sources && data.sources.length > 0) {
                            sourcesHtml = '<div class="sources"><strong>📚 信息来源：</strong>';
                            data.sources.forEach(source => {
                                sourcesHtml += `
                                    <div class="source-item">
                                        <strong>[${source.index}]</strong> ${source.content}
                                    </div>
                                `;
                            });
                            sourcesHtml += '</div>';
                        }
                        
                        resultDiv.innerHTML = `
                            <div class="result">
                                <strong>💡 答案：</strong><br>
                                ${data.answer}
                                ${sourcesHtml}
                            </div>
                        `;
                    } else {
                        resultDiv.innerHTML = `<div class="result">❌ 提问失败: ${data.detail}</div>`;
                    }
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result">❌ 错误: ${error.message}</div>`;
                }
            }
        </script>
    </body>
    </html>
    """


@app.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """上传并处理文档"""
    # 验证文件类型
    allowed_types = ['.pdf', '.docx', '.txt']
    file_ext = os.path.splitext(file.filename)[1].lower()
    
    if file_ext not in allowed_types:
        raise HTTPException(status_code=400, detail=f"不支持的文件类型，仅支持: {', '.join(allowed_types)}")
    
    # 保存文件
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, 'wb') as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # 加载文档
        text = DocumentLoader.load_document(file_path)
        
        # 切分文档
        documents = DocumentLoader.split_text(text)
        
        # 向量化存储
        agent.process_documents(documents)
        
        return UploadResponse(
            message=f"文档 '{file.filename}' 上传成功",
            filename=file.filename,
            chunks_count=len(documents)
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"处理文档失败: {str(e)}")


@app.post("/ask", response_model=Answer)
async def ask_question(question: Question):
    """提问"""
    try:
        result = agent.ask(question.question)
        return Answer(**result)
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"提问失败: {str(e)}")


@app.delete("/clear")
async def clear_documents():
    """清空所有文档"""
    try:
        agent.clear()
        return {"message": "已清空所有文档和向量数据"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"清空失败: {str(e)}")
