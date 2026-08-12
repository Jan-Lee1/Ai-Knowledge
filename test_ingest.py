from app.ingest import ingest_file



def main():

    file_path = (
        "data/uploads/company.txt"
    )


    ingest_file(
        file_path
    )



if __name__ == "__main__":
    main()