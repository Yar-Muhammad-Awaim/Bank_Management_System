from database.database_connection import DatabaseConnection

SHOW_PROCESS_ID = "SELECT @@SPID"


def main() -> None:
    with DatabaseConnection() as db_1:
        db_1.cursor.execute(SHOW_PROCESS_ID)
        print(db_1.cursor.fetchone())

    with DatabaseConnection() as db_2:
        db_2.cursor.execute(SHOW_PROCESS_ID)
        print(db_2.cursor.fetchone())

    with DatabaseConnection() as db_3:
        db_3.cursor.execute(SHOW_PROCESS_ID)
        print(db_3.cursor.fetchone())

    with DatabaseConnection() as db_4:
        db_4.cursor.execute(SHOW_PROCESS_ID)
        print(db_4.cursor.fetchone())


if __name__ == "__main__":
    main()
