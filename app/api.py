import os
from fastapi import (
    FastAPI,
    UploadFile,
    File
)
from pydantic import BaseModel
from app.rag import ask_rag
from app.ingest import ingest_file
from fastapi.middleware.cors import CORSMiddleware
from app.vector_db import (
    add_document,
    search,
    delete_by_source,
    list_sources,
)

# ==========================================
# 创建 FastAPI 应用
# ==========================================

app = FastAPI(
    title="AI Knowledge Base API"
)
# ==========================================
# CORS 配置
# 允许本地前端访问 FastAPI
# ==========================================

app.add_middleware(
    CORSMiddleware,

    # 只允许我们的本地前端
    allow_origins=[
        "http://127.0.0.1:5500"
    ],

    # 允许携带 Cookie / 身份信息
    allow_credentials=True,

    # 允许 GET / POST / DELETE 等请求
    allow_methods=["*"],

    # 允许所有请求头
    allow_headers=["*"],
)

# ==========================================
# 知识库文件上传目录
# ==========================================

UPLOAD_DIR = "data/uploads"

# 如果目录不存在，则自动创建
os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


# ==========================================
# Chat 请求数据结构
# ==========================================

class ChatRequest(BaseModel):
    """
    用户提问的数据结构。

    前端发送：

    {
        "question": "员工工作一年以后有多少天年假？"
    }
    """

    question: str


# ==========================================
# 根路径
# ==========================================

@app.get("/")
def root():
    """
    API 健康检查接口。
    """

    return {
        "message": "AI Knowledge Base API is running"
    }


# ==========================================
# RAG 问答接口
# ==========================================

@app.post("/chat")
def chat(
    request: ChatRequest
):
    """
    RAG 问答接口。

    流程：

    用户问题
        ↓
    ask_rag()
        ↓
    Vector Search
        ↓
    LLM
        ↓
    返回回答 + 来源
    """

    result = ask_rag(
        request.question
    )

    return result


# ==========================================
# 知识文件上传接口
# ==========================================

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):
    """
    上传知识库文件，并自动完成入库。

    流程：

    文件上传
        ↓
    保存到 data/uploads
        ↓
    ingest_file()
        ↓
    Chunk
        ↓
    Metadata
        ↓
    Embedding
        ↓
    Chroma
    """

    # 生成文件保存路径
    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    # 保存上传文件
    with open(
        file_path,
        "wb"
    ) as buffer:

        content = await file.read()

        buffer.write(content)


    # 自动执行知识库入库
    result = ingest_file(
        file_path
    )


    # 返回上传结果
    return {
        "message": "文件上传并入库成功",
        "filename": file.filename,
        "result": result
    }
# ==========================================
# 查看知识库文件
# ==========================================

# ==========================================
# 查看知识库文件
# ==========================================

@app.get("/documents")
def list_documents():
    """
    返回当前知识库中的所有文件。

    文件列表以 Chroma 中实际存在的知识片段为准，
    不直接扫描 data/uploads。
    """

    documents = list_sources()

    return {
        "documents": documents
    }
# ==========================================
# 删除知识库文件
# ==========================================

@app.delete("/documents/{filename}")
def delete_document(
    filename: str
):
    """
    从知识库中移除文件。

    注意：
    这里只删除 Chroma 中对应的知识片段，
    不删除 data/uploads/ 中的原始文件。
    """

    # ======================================
    # 第一步：检查原始文件是否存在
    # ======================================

    file_path = os.path.join(
        UPLOAD_DIR,
        filename
    )

    if not os.path.isfile(file_path):

        return {
            "message": "文件不存在",
            "filename": filename
        }

    # ======================================
    # 第二步：删除 Chroma 中的知识
    # ======================================

    deleted_chunks = delete_by_source(
        filename
    )

    # ======================================
    # 第三步：返回结果
    # ======================================

    return {
        "message": "文件已从知识库移除",
        "filename": filename,
        "deleted_chunks": deleted_chunks
    }