import sqlite3
from pathlib import Path

# Ruta raíz del proyecto
BASE_DIR = Path(__file__).resolve().parents[2]

# Directorio donde se almacenará la base de datos
DATABASE_DIR = BASE_DIR / "database"

# Crear el directorio si no existe
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# Ruta del archivo SQLite
DATABASE_PATH = DATABASE_DIR / "gestionpyme.db"


def get_connection():
    """
    Establece y devuelve una conexión con la base de datos SQLite.
    """
    connection = sqlite3.connect(DATABASE_PATH)

    # Permitir acceder a las columnas por su nombre
    connection.row_factory = sqlite3.Row

    return connection
