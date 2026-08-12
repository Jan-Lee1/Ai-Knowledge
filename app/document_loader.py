def load_text_file(file_path: str):
    """
    读取txt文件内容
    """

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    return text