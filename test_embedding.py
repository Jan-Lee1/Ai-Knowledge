from app.embedding import create_embedding


def main():
    text = "Python是一种高级编程语言。"

    vector = create_embedding(text)

    print("原始文本：")
    print(text)

    print("\n向量维度：")
    print(len(vector))

    print("\n向量前10个数字：")
    print(vector[:10])


if __name__ == "__main__":
    main()