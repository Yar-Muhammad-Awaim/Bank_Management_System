# TODO Implement retry vs failure
import logging
from collections.abc import Callable
from functools import wraps

import pyodbc

logger = logging.getLogger(__name__)


def handle_pyodbc_errors(func: Callable):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except pyodbc.InterfaceError as e:
            logger.exception("An interface error occurred: %s", e)
        except pyodbc.DataError as e:
            logger.exception("A data error occurred: %s", e)
        except pyodbc.OperationalError as e:
            logger.exception("An operation error occurred: %s", e)
        except pyodbc.ProgrammingError as e:
            logger.exception("A programming error occurred: %s", e)
        except pyodbc.IntegrityError as e:
            logger.exception("An integrity error occurred: %s", e)
        except pyodbc.InternalError as e:
            logger.exception("An internal error occurred: %s", e)
        except pyodbc.NotSupportedError as e:
            logger.exception("Not supported error occurred: %s", e)
        except pyodbc.DatabaseError as e:
            logger.exception("A database error occurred: %s", e)
        except pyodbc.Error as e:
            logger.exception("A pyodbc error occurred: %s", e)
        except pyodbc.Warning as e:
            logger.warning("A pyodbc warning occurred: %s", e)
        except Exception as e:
            logger.exception("An error occurred: %s", e)

    return wrapper
