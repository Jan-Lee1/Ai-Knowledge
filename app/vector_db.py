import chromadb

from app.embedding import create_embedding


# ==========================================
# 创建 Chroma 客户端
# ==========================================

client = chromadb.PersistentClient(
    path="./data/chroma_db"
)


# ==========================================
# 获取知识库 Collection
# ==========================================

collection = client.get_or_create_collection(
    name="knowledge_base"
)


# ==========================================
# 添加知识
# ==========================================

def add_document(
    text: str,
    metadata: dict = None,
):
    """
    将一个知识片段保存到 Chroma。
    """

    vector = create_embedding(
        text
    )

    collection.add(
        ids=[str(hash(text))],
        embeddings=[vector],
        documents=[text],
        metadatas=[metadata],
    )


# ==========================================
# 向量搜索
# ==========================================

def search(
    query: str,
    top_k=3,
):
    """
    根据用户问题进行向量搜索。
    """

    query_vector = create_embedding(
        query
    )

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k,
    )

    return results


# ==========================================
# 根据文件来源删除知识
# ==========================================

def delete_by_source(
    source: str
):
    """
    删除指定来源的所有知识片段。

    例如：

    source = "company.txt"

    会删除：

    company.txt
    chunk 0
    chunk 1
    chunk 2
    ...

    对应的所有 Chroma 数据。
    """

    # 先找到这个文件对应的所有记录
    result = collection.get(
        where={
            "source": source
        }
    )

    # 获取这些记录的 ID
    ids = result.get(
        "ids",
        []
    )

    # 没找到对应知识
    if not ids:
        return 0

    # 根据 ID 删除
    collection.delete(
        ids=ids
    )

    # 返回删除的 Chunk 数量
    return len(ids)
# ==========================================
# 获取知识库中的所有文件来源
# ==========================================

def list_sources():
    """
    返回当前 Chroma 知识库中存在的所有文件来源。

    例如：

    [
        "test.txt",
        "company.txt"
    ]
    """

    # 获取 Chroma 中所有记录的 metadata
    result = collection.get(
        include=["metadatas"]
    )

    metadatas = result.get(
        "metadatas",
        []
    )

    # 使用 set 自动去重
    sources = set()

    for metadata in metadatas:

        # metadata 为空时跳过
        if not metadata:
            continue

        source = metadata.get(
            "source"
        )

        if source:
            sources.add(
                source
            )

    # 转换成列表并排序
    return sorted(
        sources
    )