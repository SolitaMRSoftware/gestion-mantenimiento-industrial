from gestion_mantenimiento.conexion import obtener_conexion
import psycopg
from datetime import datetime


# Listar equipos
def listar_equipos() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")

    cursor = conexion.cursor()

    try:
        cursor.execute('SELECT codigo_equipo, nombre_equipo, tipo_equipo, fecha_incorporacion, nombre_sector FROM equipos LEFT JOIN sectores ON equipos.sector_id = sectores.id')
        lista_equipos: list[tuple] = cursor.fetchall()

        if lista_equipos:
            for e in lista_equipos:
                print(f"Código: {e[0]}\nNombre: {e[1]}\nTipo: {e[2]}\nFecha: {e[3]}\nSector: {e[4]}\n")
        else:
            print("No hay equipos registrados")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Buscar equipos
def buscar_equipos() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")

    cursor = conexion.cursor()

    try:
        codigo_valido: bool = False
        while codigo_valido == False:
            codigo_e: str = input("Ingrese el código del equipo: ").strip()

            if codigo_e == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT codigo_equipo, nombre_equipo, tipo_equipo, fecha_incorporacion, nombre_sector FROM equipos LEFT JOIN sectores ON equipos.sector_id = sectores.id WHERE codigo_equipo = %s', (codigo_e,))
                equipo_recuperado: tuple | None = cursor.fetchone()

                if equipo_recuperado:
                    codigo_valido = True

                if equipo_recuperado:
                    print(f"Equipo encontrado\nCódigo: {equipo_recuperado[0]}\nNombre: {equipo_recuperado[1]}\nTipo: {equipo_recuperado[2]}\nFecha: {equipo_recuperado[3]}\nSector: {equipo_recuperado[4]}\n")
                else:
                    print("El equipo no existe")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Ingresar equipos
def ingresar_equipo() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")

    cursor = conexion.cursor()
    try:
        codigo_equipo_valido: bool = False
        while codigo_equipo_valido == False:
            try:
                codigo_equipo: str = input("Ingrese código del equipo: ").strip()
                if codigo_equipo == "":
                    print("Campo vacío")
                else:
                    cursor.execute('SELECT codigo_equipo FROM equipos WHERE codigo_equipo=%s', (codigo_equipo,))
                    codigo_existe: tuple | None = cursor.fetchone()

                    if codigo_existe:
                        print("El código ya existe")
                    else:
                        codigo_equipo_valido = True
            except psycopg.Error as error:
                conexion.rollback()
                print(f"Ocurrió un error: {error}")
                return

        nombre_equipo_valido: bool = False
        while nombre_equipo_valido == False:
            nombre_equipo: str = input("Ingrese el nombre del equipo: ").strip()

            if nombre_equipo != "":
                nombre_equipo_valido = True
            else:
                print("Campo vacío")

        tipo_equipo_valido: bool = False
        while tipo_equipo_valido == False:
            tipo_equipo: str = input("Ingrese el tipo del equipo: ").strip()
            if tipo_equipo != "":
                tipo_equipo_valido = True
            else:
                print("Campo vacío")

        fecha_valida: bool = False
        while fecha_valida == False:
            try:
                fecha: str = input("Ingrese fecha de incorporación con formato AAAA-MM-DD: ")
                fecha_ingresada: datetime = datetime.strptime(fecha, "%Y-%m-%d")

                if fecha == fecha_ingresada.strftime("%Y-%m-%d"):
                    fecha_valida = True
                else:
                    print("Formato de fecha inválido")
            except ValueError:
                print("Fecha inválida")

        try:
            cursor.execute('SELECT id, nombre_sector FROM sectores')
            lista_sectores: list[tuple] = cursor.fetchall()

            print(f"Seleccione el sector al que pertenece el equipo")
            for s in lista_sectores:
                print(f"Id:{s[0]} - {s[1]}")
        except psycopg.Error as error:
            conexion.rollback()
            print(f"Ocurrió un error: {error}")
            return

        # Validación de tipo: el ID debe ser un entero
        sector_valido: bool = False
        try:
            while sector_valido == False:
                try:
                    sector: int = int(input("Ingrese id del sector: "))

                    cursor.execute('SELECT id FROM sectores WHERE id=%s', (sector,))
                    sector_existe: tuple | None = cursor.fetchone()

                    if sector_existe:
                        sector_valido = True
                    else:
                        sector_valido = False
                        print("El sector no es válido")
                except ValueError:
                    print("Dato incorrecto. Vuelva a ingresarlo")
        except psycopg.Error as error:
            conexion.rollback()
            print(f"Ocurrió un error: {error}")
            return

        try:
            cursor.execute('INSERT INTO equipos (codigo_equipo, nombre_equipo, tipo_equipo, fecha_incorporacion, sector_id) VALUES (%s,%s,%s,%s,%s)', (codigo_equipo, nombre_equipo, tipo_equipo, fecha, sector))
            conexion.commit()
            print("Guardado exitoso")

        except psycopg.Error as error:
            conexion.rollback()
            print(f"Error al registrar el equipo: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# MODIFICAR
def modificar_equipo() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()
    
    try:
        codigo_valido: bool = False
        nombre_valido: bool = False
        tipo_valido: bool = False

        while codigo_valido == False:
            codigo_equipo: str = input("Ingrese código equipo: ").strip()
            if codigo_equipo == "":
                print("Campo vacío")
            else:
                # Validación de codigo de equipo
                try:
                    cursor.execute('SELECT codigo_equipo FROM equipos WHERE codigo_equipo = %s', (codigo_equipo,))
                    codigo_existe: tuple | None = cursor.fetchone()

                    if codigo_existe:
                        codigo_valido = True
                    else:
                        print("El equipo no existe")

                except psycopg.Error as error:
                    conexion.rollback()
                    print(f"Ocurrió un error: {error}")
                    return
                

        if codigo_existe:
            while nombre_valido == False:
                nuevo_nombre: str = input("Ingrese nuevo nombre: ").strip()
                if nuevo_nombre != "":
                    nombre_valido = True
                else:
                    print("Campo vacío")

            while tipo_valido == False:
                nuevo_tipo: str = input("Ingrese nuevo tipo: ").strip()

                if nuevo_tipo != "":
                    tipo_valido = True
                else:
                    print("Campo vacío")
            try:
                cursor.execute('UPDATE equipos SET nombre_equipo=%s, tipo_equipo=%s WHERE codigo_equipo =%s', (nuevo_nombre, nuevo_tipo, codigo_equipo))

                if cursor.rowcount == 1:
                    conexion.commit()
                    print("Modificación exitosa")
                else:
                    print("No se encontró el equipo")

            except psycopg.Error as error:
                conexion.rollback()
                print(f"Ocurrió un error: {error}")
        else:
            print("El equipo no existe")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


#ELIMINAR 
def eliminar_equipo() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")

    cursor = conexion.cursor()

    elimina_valido: bool = False
    try:
        while elimina_valido == False:
            codigo_equipo: str = input("Ingrese el código del equipo: ").strip()
            if codigo_equipo == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT codigo_equipo FROM equipos WHERE codigo_equipo=%s', (codigo_equipo,))
                codigo_equipo_existe: tuple | None = cursor.fetchone()

                if codigo_equipo_existe:
                    elimina_valido = True
                else:
                    print("El codigo no existe")

        if codigo_equipo_existe:
            print("El equipo fue encontrado")
            confirma: str = input("¿Seguro quiere eliminar? SI/NO: ").strip().upper()

            if confirma == "SI":
                cursor.execute('DELETE FROM equipos WHERE codigo_equipo = %s', (codigo_equipo,))
                if cursor.rowcount == 1:
                    conexion.commit()
                    print("Eliminación exitosa")
                else:
                    print("No se encontró el equipo")
            else:
                print("Eliminación cancelada")
                
    except psycopg.Error as error:
        conexion.rollback()
        print(f"Ocurrió un error: {error}")
    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")
