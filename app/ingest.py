from app.document_loader import load_text_file
from app.chunker import split_text
from app.vector_db import add_document
import os


def ingest_file(
    file_path:str
):

    # 1.读取文件
    text = load_text_file(
        file_path
    )


    # 2.文本切分
    chunks = split_text(
        text
    )

    # 统一来源格式：
    # 只保存文件名，不保存完整路径
    source = os.path.basename(file_path)

    # 3.逐个保存
    for chunk in chunks:


        metadata = {

            # 文件来源
            "source": source,

            # chunk编号
            "chunk_id": chunk["chunk_id"]
        }


        add_document(

            # 保存文本
            chunk["content"],

            # 保存来源信息
            metadata

        )


    print(
        f"成功导入 {len(chunks)} 个知识片段"
    )

    return {
        "chunks": len(chunks)
    }