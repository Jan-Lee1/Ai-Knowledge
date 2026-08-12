from app.embedding import create_embedding
from app.similarity import cosine_similarity


def main():
    query = "员工一年有多少天年假？"

    documents = [
        "员工入职满一年后，可以享受5天带薪年假。",
        "员工每天需要按时上下班，并遵守公司的考勤制度。",
        "公司春节期间会安排员工休假。",
    ]

    query_vector = create_embedding(query)

    results = []

    for document in documents:
        document_vector = create_embedding(document)

        score = cosine_similarity(
            query_vector,
            document_vector,
        )

        results.append(
            {
                "document": document,
                "score": score,
            }
        )

    results.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    print("用户问题：")
    print(query)

    print("\n搜索结果：")

    for index, result in enumerate(results, start=1):
        print(f"\n{index}. 相似度：{result['score']:.4f}")
        print(result["document"])


if __name__ == "__main__":
    main()