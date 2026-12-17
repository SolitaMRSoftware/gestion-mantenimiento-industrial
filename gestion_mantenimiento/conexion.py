import psycopg
from os import getenv

db_password: str | None = getenv("DB_PASSWORD") 

def obtener_conexion() -> psycopg.Connection:

    if db_password is None or db_password =="":
        raise ValueError("Falta configurar contraseña")
    
    conexion = psycopg.connect(
        dbname='gestion_mantenimiento_industrial',
        user='postgres',
        password=db_password,
        host='localhost',
        port=5432
    )
    return conexion

  

