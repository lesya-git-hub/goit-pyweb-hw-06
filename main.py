from sqlalchemy import text
from models import Session


def run_query(filename):
    session = Session()

    with open(filename, "r", encoding="utf-8") as file:
        sql = file.read()

    result = session.execute(text(sql))

    for row in result:
        print(row)

    session.close()


if __name__ == "__main__":
    run_query("queries/query_12.sql")