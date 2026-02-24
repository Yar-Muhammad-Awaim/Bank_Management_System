from os import getenv

from dotenv import load_dotenv


class Database:
    def __init__(self):
        load_dotenv(verbose=True)
        self._driver = getenv("DRIVER")
        self._server = getenv("SERVER")
        self._database = getenv("DATABASE")
        self._user = getenv("USER")
        self._password = getenv("PWD")

    @property
    def connection_string(self):
        return (
            f"DRIVER={self._driver};"
            f"SERVER={self._server};"
            f"DATABASE={self._database};"
            f"UID={self._user};"
            f"PWD={self._password};"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
        )


db = Database()
print(db.connection_string)
