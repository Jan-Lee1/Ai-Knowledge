# AI Knowledge Base

一个基于 RAG（Retrieval-Augmented Generation）的本地 AI 知识库问答系统。

## 项目简介

本项目用于学习和实践 RAG 知识库系统的完整流程。

用户可以上传知识文件，系统会自动完成：

1. 文档读取
2. 文本切分
3. Embedding 向量化
4. 向量数据库存储
5. 相似度检索
6. LLM 生成回答
7. 知识来源引用

同时提供简单的 Web UI，用于知识文件管理和 RAG 问答。

---

## 项目架构

```text
                    用户
                     │
                     ▼
                Frontend UI
                     │
                     ▼
                  FastAPI
                 /       \
                /         \
           文件上传        RAG问答
              │              │
              ▼              ▼
       document_loader     Embedding
              │              │
              ▼              ▼
           chunker       Vector Search
              │              │
              ▼              ▼
          Embedding        ChromaDB
              │              │
              └──────┬───────┘
                     │
                     ▼
                    LLM
                     │
                     ▼
              回答 + 知识来源


##项目结构

AI-Knowledge/
│
├── app/
│   ├── api.py              # FastAPI API 接口
│   ├── config.py           # 环境变量配置
│   ├── document_loader.py  # 文档读取
│   ├── chunker.py          # 文本切分
│   ├── embedding.py        # Embedding 向量生成
│   ├── ingest.py           # 知识入库流程
│   ├── vector_db.py        # ChromaDB 操作
│   ├── similarity.py       # 相似度检索
│   ├── rag.py              # RAG 核心流程
│   ├── llm.py              # LLM 调用
│   ├── citation.py         # 知识来源引用
│   └── metadata.py         # Metadata 管理
│
├── frontend/
│   ├── index.html          # Web 页面
│   ├── app.js              # 前端逻辑
│   └── style.css           # 页面样式
│
├── data/
│   ├── uploads/            # 上传的知识文件
│   └── chroma_db/          # Chroma 向量数据库
│
├── test_*.py               # 项目测试文件
├── requirements.txt        # Python 依赖
└── README.md               # 项目说明

##核心流程

###知识入库

上传文件
   ↓
保存到 data/uploads
   ↓
Document Loader
   ↓
文本内容
   ↓
Chunk
   ↓
Embedding
   ↓
Metadata
   ↓
ChromaDB

###RAG问答

用户问题
   ↓
问题 Embedding
   ↓
Vector Search
   ↓
获取相关知识片段
   ↓
LLM
   ↓
回答
   +
知识来源引用

##环境要求：
Python 3.12
FastAPI
Uvicorn
ChromaDB
OpenAI SDK
python-dotenv

##安装

克隆项目：

git clone https://github.com/Jan-Lee1/Ai-Knowledge.git

进入项目目录：

cd Ai-Knowledge

创建虚拟环境：

python -m venv .venv

Windows PowerShell 激活虚拟环境：

.\.venv\Scripts\Activate.ps1

安装依赖：

pip install -r requirements.txt

##环境变量

在项目根目录创建 .env 文件。

配置：

LLM_API_KEY=your_api_key
LLM_BASE_URL=your_base_url
LLM_MODEL=your_model
EMBEDDING_MODEL=your_embedding_model

.env 用于保存本地环境变量和 API Key。

不要将 .env 提交到 GitHub。

##启动项目

启动 FastAPI：

uvicorn app.api:app --reload

启动成功后，FastAPI 默认运行在：

http://127.0.0.1:8000

前端页面：

frontend/index.html

##当前功能

 知识文件上传
 知识文件删除
 知识文件列表
 TXT 文本读取
 文本 Chunk 切分
 Embedding 向量化
 ChromaDB 向量存储
 相似度检索
 RAG 问答
 知识来源引用
 无相关知识时拒绝回答
 Web UI

##当前限制

目前 Document Loader 主要支持普通 TXT 文本文件。

暂不支持：

PDF
DOC
DOCX
图片 OCR

后续可以扩展不同类型的 Document Loader。

##测试

项目包含多个测试文件，例如：

test_api.py
test_citation.py
test_documents.py
test_embedding.py
test_ingest.py
test_llm.py
test_rag.py
test_similarity.py
test_vector_db.py

运行测试：

pytest

##项目定位

这是一个用于学习和实践 RAG 技术的项目。

重点学习内容包括：

LLM
Embedding
Vector Database
Chunking
Similarity Search
RAG
Metadata
Citation
FastAPI
前后端交互
