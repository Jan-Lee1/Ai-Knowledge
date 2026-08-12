from app.llm import ask_llm


def main():
    question = "什么是RAG？"

    answer = ask_llm(question)

    print("用户：")
    print(question)

    print("\nAI：")
    print(answer)


if __name__ == "__main__":
    main()