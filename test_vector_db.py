from app.vector_db import (
    add_document,
    search,
)


def main():


    documents = [

        {
            "text":
            "员工入职满一年后，可以享受5天带薪年假。",

            "metadata":
            {
                "source":"test.txt",
                "chunk_id":0
            }
        },


        {
            "text":
            "员工每天需要按时上下班，并遵守公司的考勤制度。",

            "metadata":
            {
                "source":"test.txt",
                "chunk_id":1
            }
        },


        {
            "text":
            "公司春节期间会安排员工休假。",

            "metadata":
            {
                "source":"test.txt",
                "chunk_id":2
            }
        }

    ]


    for doc in documents:

        add_document(
            doc["text"],
            doc["metadata"]
        )


    result = search(
        "员工年假",
        top_k=3
    )


    print(result["documents"])

    print(result["metadatas"])



if __name__ == "__main__":

    main()