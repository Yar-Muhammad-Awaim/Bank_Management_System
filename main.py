from database.database_connection import DatabaseConnection


def main() -> None:
    with DatabaseConnection() as db:
        db.cursor.execute("SELECT @@version")
        print(db.cursor.fetchone())


if __name__ == "__main__":
    main()
