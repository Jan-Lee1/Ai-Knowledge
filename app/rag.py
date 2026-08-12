from app.vector_db import search
from app.llm import ask_llm
from app.citation import format_citations


def ask_rag(question: str):

    # 1. 从向量数据库检索相关知识
    result = search(
        question,
        top_k=3
    )

    # Chroma返回的数据结构：
    # documents -> [[文档1, 文档2, 文档3]]
    documents = result["documents"][0]
    metadatas = result["metadatas"][0]


    # 2. 将检索结果组合成上下文
    context = "\n".join(
        documents
    )


    # 3. 构造给LLM的提示词
    prompt = f"""
你是一个企业知识库AI助手。

请严格根据下面提供的知识库内容回答问题。

规则：
1. 只能使用知识库中的信息。
2. 如果知识库没有相关答案，请明确说明。
3. 不要编造信息。


【知识库内容】

{context}


【用户问题】

{question}
"""


    # 4. 调用大语言模型生成答案
    answer = ask_llm(
        prompt
    )

    citations = format_citations(
        metadatas
    )

    return {
        "answer": answer,
        "citations": citations
    }