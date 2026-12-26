from app.database.connection import get_connection


def test_database_connection():
    connection = get_connection()

    assert connection is not None

    connection.close()


def test_database_path_exists():
    connection = get_connection()

    database_path = connection.execute(
        "PRAGMA database_list"
    ).fetchone()["file"]

    connection.close()

    assert database_path.endswith("gestionpyme.db")
