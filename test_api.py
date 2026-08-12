import requests


def main():

    # API地址
    url = "http://127.0.0.1:8000/chat"

    # 模拟用户问题
    data = {
        "question": "员工工作一年以后有多少天年假？"
    }

    # 向API发送POST请求
    response = requests.post(
        url,
        json=data
    )

    # 打印HTTP状态码
    print("状态码：")
    print(response.status_code)

    # 打印API返回结果
    print("\nAPI返回：")
    print(response.json())


if __name__ == "__main__":
    main()
