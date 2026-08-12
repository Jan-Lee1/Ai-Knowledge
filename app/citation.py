def format_citations(metadatas):
    """
    将 Chroma 返回的 metadata
    转换成用户可以阅读的来源信息。

    参数：
        metadatas:
            Chroma 查询返回的 metadata 列表。

    返回：
        citations:
            格式化后的来源列表。
    """

    citations = []

    # 遍历每一个知识片段的 metadata
    for metadata in metadatas:

        # 获取来源文件
        source = metadata.get(
            "source",
            "未知来源"
        )

        # 获取知识片段编号
        chunk_id = metadata.get(
            "chunk_id",
            "未知"
        )

        # 组合成人类可读的来源
        citation = (
            f"来源文件：{source} | "
            f"知识片段：{chunk_id}"
        )

        citations.append(citation)

    return citations