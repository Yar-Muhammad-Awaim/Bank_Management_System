# TODO Implement Connection Pooling
import logging

import pyodbc

from ._database import Database
from .connection import Connection
from .error_handling import handle_pyodbc_errors

logger = logging.getLogger(__name__)


class DatabaseConnection(Connection):
    def __init__(self):
        self.database: Database = Database()
        self.connection = self.connect()
        self.cursor = self.connection.cursor()

    @handle_pyodbc_errors
    def connect(self) -> pyodbc.Connection:
        connection = pyodbc.connect(self.database.connection_string, timeout=5)
        return connection

    @handle_pyodbc_errors
    def disconnect(self):
        self.connection.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
