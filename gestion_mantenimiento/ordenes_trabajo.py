from gestion_mantenimiento.conexion import obtener_conexion
import psycopg
from datetime import datetime

# Listar órdenes
def listar_ordenes() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        cursor.execute('SELECT codigo_unico, fecha_apertura, estado, prioridad, mantenimiento, equipo_id, codigo_equipo, nombre_equipo FROM ordenes_trabajo INNER JOIN equipos ON ordenes_trabajo.equipo_id = equipos.id')
        lista_ordenes: list[tuple] = cursor.fetchall()

        for o in lista_ordenes:
            print(f"Código único: {o[0]}\nFecha apertura: {o[1]}\nEstado: {o[2]}\nPrioridad:{o[3]}\nMantenimiento: {o[4]}\nEquipo id: {o[5]}\nCódigo equipo: {o[6]}\nNombre equipo: {o[7]}\n")
    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Buscar órdenes
def buscar_orden() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        codigo_valido: bool = False
        while codigo_valido == False:
            codigo_o: str = input("Ingresar código de órden: ").strip()
            if codigo_o == "":
                print("Campo vacío")
            else:
                cursor.execute('SELECT codigo_unico, fecha_apertura, estado, prioridad, mantenimiento, equipo_id, codigo_equipo, nombre_equipo FROM ordenes_trabajo INNER JOIN equipos ON ordenes_trabajo.equipo_id = equipos.id WHERE codigo_unico = %s', (codigo_o,))
                orden_encontrada: tuple | None = cursor.fetchone()

                if orden_encontrada:
                    codigo_valido = True
                else:
                    print("Orden inexistente")

        if orden_encontrada:
            print(f"Código único: {orden_encontrada[0]}\nFecha apertura: {orden_encontrada[1]}\nEstado: {orden_encontrada[2]}\nPrioridad: {orden_encontrada[3]}\nMantenimiento: {orden_encontrada[4]}\nEquipo id: {orden_encontrada[5]}\nCódigo equipo: {orden_encontrada[6]}\nNombre equipo: {orden_encontrada[7]}\n")
        else:
            print("Orden inexistente")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


#Insertar orden
def ingresar_orden() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        codigo_valido:bool = False
        while codigo_valido == False:
            codigo_unico:str = input("Ingrese código único de la orden: ").strip()

            if codigo_unico == "":
                print("Campo vacío")
            else:
                # validación de código
                cursor.execute('SELECT codigo_unico FROM ordenes_trabajo WHERE codigo_unico =%s', (codigo_unico,))
                orden_existe: tuple | None = cursor.fetchone()

                if orden_existe:
                    print("El código de orden ya existe")
                else:             
                    codigo_valido= True

        # validar fecha
        fecha_valida: bool = False
        while fecha_valida==False:
            try:
                fecha: str = input("Ingrese fecha apertura con formato AAAA-MM-DD: ").strip()
                fecha_ingresada: datetime = datetime.strptime(fecha, "%Y-%m-%d")

                if fecha == fecha_ingresada.strftime("%Y-%m-%d"):
                    fecha_valida = True
                else:
                    print("Formato de fecha inválido")
            except ValueError:
                print("Fecha inválida")

        estado_valido: bool = False
        while estado_valido == False:
            estado: str = input("Ingrese estado: ").strip()
            if estado == "":
                print("Campo vacío")
            elif estado == "Pendiente" or estado == "En proceso" or estado== "Finalizada":
                estado_valido = True
            else:
                print("Estado inválido")

        prioridad_valida: bool = False
        while prioridad_valida == False:
            prioridad: str = input("Ingrese prioridad Alta, Media o Baja: ").strip()
            if prioridad == "":
                print("Campo vacío")
            elif prioridad == "Alta" or prioridad =="Media" or prioridad == "Baja":
                prioridad_valida = True
            else:
                print("Dato inválido")

        mantenimiento_valido: bool = False
        while mantenimiento_valido == False:
            mantenimiento:str = input("Ingrese descripción del mantenimiento: ").strip()
            if mantenimiento == "":
                print("Campo vacío")
            else:
                mantenimiento_valido = True

        id_equipo_valido:bool = False
        while id_equipo_valido == False:
            id_equipo_ingresado: str = input("Ingrese id del equipo asociado: ").strip()
            if id_equipo_ingresado == "":
                print("Campo vacío")
            else:
                try:
                    id_equipo: int = int(id_equipo_ingresado)
                    cursor.execute('SELECT id FROM equipos WHERE id = %s', (id_equipo,))
                    id_existe: tuple | None = cursor.fetchone()

                    if id_existe:
                        print("Equipo encontrado")
                        id_equipo_valido = True
                    else:
                        print("El equipo no existe. Id inválido")
                except ValueError:
                    print("El id_equipo debe ser un entero")
                
        cursor.execute('INSERT INTO ordenes_trabajo (codigo_unico, fecha_apertura, estado, prioridad, mantenimiento, equipo_id) VALUES (%s,%s,%s,%s,%s,%s)', (codigo_unico, fecha, estado, prioridad, mantenimiento, id_equipo))

        conexion.commit()
        print("Guardado exitoso")
    
    except psycopg.Error as error:
        conexion.rollback()
        print(f"Error al registrar la orden {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Modificar orden
def modificar_orden() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        codigo_unico_valido:bool = False
        e_valido:bool = False
        p_valida:bool = False
        m_valido:bool = False

        while codigo_unico_valido == False:
            codigo_unico:str = input("Ingrese código único orden: ").strip()

            if codigo_unico == "":
                print("Campo vacío")
            else:
                # Validación código orden
                cursor.execute('SELECT codigo_unico FROM ordenes_trabajo WHERE codigo_unico = %s', (codigo_unico,))
                codigo_unico_existe:tuple | None = cursor.fetchone()

                if codigo_unico_existe:
                    codigo_unico_valido = True
                else:
                    print("Código inexistente")

        if codigo_unico_existe:
            print("La orden fue encontrada")

            while e_valido == False:
                nuevo_estado:str = input("Ingrese nuevo estado Pendiente, En proceso o Finalizada: ").strip()
                if nuevo_estado == "":
                    print("Campo vacío")
                elif nuevo_estado == "Pendiente" or nuevo_estado == "En proceso" or nuevo_estado == "Finalizada":
                    e_valido = True
                else:
                    print("Estado inválido")

            while p_valida == False:
                nueva_prioridad:str = input("Ingrese nuevo prioridad Alta, Media o Baja: ").strip()
                if nueva_prioridad == "":
                    print("Campo vacío")
                elif nueva_prioridad == "Alta" or nueva_prioridad == "Media" or nueva_prioridad == "Baja":
                    p_valida = True
                else:
                    print("Prioridad inválida")

            while m_valido == False:
                nuevo_mantenimiento:str = input("Ingrese nuevo mantenimiento: ").strip()
                if nuevo_mantenimiento!="":
                    m_valido = True
                else:
                    print("Campo vacío")
        
            cursor.execute('UPDATE ordenes_trabajo SET estado=%s, prioridad=%s, mantenimiento=%s WHERE codigo_unico=%s', (nuevo_estado, nueva_prioridad, nuevo_mantenimiento, codigo_unico))

            if cursor.rowcount == 1:
                conexion.commit()
                print("Modificación exitosa")
            else:
                print("No se realizaron modificaciones")
        else:
            print("La orden no existe")
    
    except psycopg.Error as error:
        conexion.rollback()
        print(f"Ocurrió un error: {error}")
    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


def eliminar_orden() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        codigo_orden_valido:bool = False
        while codigo_orden_valido == False:
            codigo_unico:str = input("Ingrese código de orden: ").strip()

            if codigo_unico == "":
                print("Campo vacío")
            else:
                # Validación código orden
                cursor.execute('SELECT codigo_unico FROM ordenes_trabajo WHERE codigo_unico = %s', (codigo_unico,))
                codigo_unico_existe: tuple | None = cursor.fetchone()

                if codigo_unico_existe: 
                    codigo_orden_valido = True
                else:
                    print("El código de orden no existe")
        
        if codigo_unico_existe:
            print("La orden fue encontrada")
            confirma:str = input("¿Seguro quiere eliminar? SI/NO: ").strip().upper()

            if confirma == "SI":
                cursor.execute('DELETE FROM ordenes_trabajo WHERE codigo_unico = %s', (codigo_unico,))
                if cursor.rowcount == 1:
                    conexion.commit()
                    print("Eliminación exitosa")
                else:
                    print("No se encontró el código de orden")
            else:
                print("Eliminación cancelada")
        else:
            print("La orden no existe")
    except psycopg.Error as error:
        conexion.rollback()
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")
