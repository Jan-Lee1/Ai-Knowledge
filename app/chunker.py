def split_text(
    text: str,
    chunk_size: int = 200
):
    """
    将文本切分为多个chunk

    返回：
    [
        {
            "content": "...",
            "chunk_id": 0
        }
    ]
    """


    chunks = []


    for i in range(
        0,
        len(text),
        chunk_size
    ):

        chunk = text[
            i:i + chunk_size
        ]


        chunks.append(
            {
                "content": chunk,

                # 当前片段编号
                "chunk_id": len(chunks)
            }
        )


    return chunks