from gestion_mantenimiento.conexion import obtener_conexion
import psycopg

#Listar sectores

def listar_sectores() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        cursor.execute('SELECT id, nombre_sector, descripcion,responsable FROM sectores')
        lista_sectores:list[tuple] = cursor.fetchall()

        for s in lista_sectores:
            print(f"Id: {s[0]}\nSector: {s[1]}\nDescripción: {s[2]}\nResponsable: {s[3]}\n")
    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


#Buscar sectores
def buscar_sector() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        sector_valido:bool = False
        while sector_valido == False:
            nombre_sector:str = input("Ingrese nombre sector: ").strip()

            if nombre_sector == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT nombre_sector, descripcion, responsable FROM sectores WHERE nombre_sector=%s', (nombre_sector,))
                sector:tuple | None = cursor.fetchone()

                if sector:
                    sector_valido = True
                    print(f"Sector encontrado\nSector: {sector[0]}\nDescripción: {sector[1]}\nResponsable: {sector[2]}\n")
                else:
                    print("El sector no existe")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


#Ingresar sectores
def ingresar_sector() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        sector_valido:bool = False
        while sector_valido == False:
            nombre_sector:str = input("Ingrese nombre sector: ").strip()
            if nombre_sector == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT nombre_sector FROM sectores WHERE nombre_sector=%s', (nombre_sector,))
                sector_existe: tuple | None = cursor.fetchone()
                
                if sector_existe:
                    print("El sector ya existe")
                else:
                    sector_valido = True

        descripcion_valida:bool = False
        while descripcion_valida == False:
            descripcion:str = input("Ingrese descripción: ").strip()
            if descripcion == "":
                print("Campo vacío")
            else:
                descripcion_valida= True

        responsable_valido:bool = False
        while responsable_valido == False:
            responsable:str = input("Ingrese responsable: ").strip()
            if responsable == "":
                print("Campo vacío")
            else:
                responsable_valido = True

        cursor.execute('INSERT INTO sectores(nombre_sector, descripcion, responsable) VALUES (%s, %s, %s)', (nombre_sector, descripcion, responsable))
        conexion.commit()
        print("Guardado exitoso")

    except psycopg.Error as error:
        conexion.rollback()
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Modificar sector
def modificar_sector() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    nombre_valido:bool = False
    descripcion_valida:bool = False
    responsable_valido:bool = False

    try:
        while nombre_valido == False:
            nombre_sector:str = input("Ingrese nombre de sector: ").strip()
            if nombre_sector == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT nombre_sector FROM sectores WHERE nombre_sector=%s', (nombre_sector,))
                sector_existe:tuple | None = cursor.fetchone()

                if sector_existe:
                    nombre_valido = True
                    print("Sector encontrado")
                    
                    while descripcion_valida == False:
                        nueva_descripcion:str = input("Ingrese nueva descripción: ").strip()
                        if nueva_descripcion == "":
                            print("Campo vacío")
                        else:
                            descripcion_valida = True

                    while responsable_valido == False:
                        nuevo_responsable:str = input("Ingrese nuevo responsable: ").strip()
                        if nuevo_responsable == "":
                            print("Campo vacío")
                        else:
                            responsable_valido = True
                    cursor.execute('UPDATE sectores SET descripcion=%s, responsable=%s WHERE nombre_sector =%s', (nueva_descripcion, nuevo_responsable, nombre_sector))

                    if cursor.rowcount == 1:
                        conexion.commit()
                        print("Guardado exitoso")
                    else:
                        print("No se realizaron modificaciones")
                else:
                    print("Sector no encontrado")
    except psycopg.Error as error:
        conexion.rollback()
        print(f"Ocurrió un error: {error}")
    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Eliminar sector
def eliminar_sector() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    elimina_valido:bool = False
    try:
        while elimina_valido == False:
            nombre_sector:str = input("Ingrese nombre sector: ").strip()
            if nombre_sector == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT nombre_sector FROM sectores WHERE nombre_sector=%s', (nombre_sector,))
                sector_existe:tuple | None = cursor.fetchone()

                if sector_existe:
                    print("Sector encontrado")
                    elimina_valido = True
                    confirma:str = input("¿Seguro quiere eliminar? SI/NO: ").strip().upper()
                    if confirma =="SI":
                        cursor.execute('DELETE FROM sectores WHERE nombre_sector=%s', (nombre_sector,))
                        if cursor.rowcount == 1:
                            conexion.commit()
                            print("Eliminación exitosa")
                        else:
                            print("No se produjo la eliminación")
                    else:
                         print("Eliminación cancelada")
                else:
                    print("El sector no existe")
    except psycopg.Error as error:
        conexion.rollback()
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")
    