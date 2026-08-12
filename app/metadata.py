def create_metadata(
    source: str,
    chunk_id: int
):
    """
    创建知识片段元数据
    """

    return {
        "source": source,
        "chunk_id": chunk_id,
    }