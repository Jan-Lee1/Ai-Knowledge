from app.rag import ask_rag



def main():

    question = (
        "员工工作一年以后有多少天年假？"
    )


    result = ask_rag(
        question
    )


    print("用户问题:")
    print(question)


    print("\nAI回答:")

    print(
        result["answer"]
    )


    print("\n知识来源:")

    for citation in result["citations"]:

        print(citation)



if __name__ == "__main__":
    main()