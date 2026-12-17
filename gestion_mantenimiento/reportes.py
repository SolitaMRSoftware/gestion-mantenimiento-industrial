from gestion_mantenimiento.conexion import obtener_conexion
import psycopg

# Informe 1
def reporte_ordenes_por_equipo() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:

        cursor.execute('SELECT codigo_equipo, nombre_equipo, COUNT(ordenes_trabajo.id) FROM equipos LEFT JOIN ordenes_trabajo ON equipos.id = ordenes_trabajo.equipo_id GROUP BY equipos.id')

        cantidad_ordenes:list[tuple] = cursor.fetchall()

        for o in cantidad_ordenes:
            print(f"Código equipo: {o[0]}\nNombre equipo: {o[1]}\nCantidad órdenes: {o[2]}\n")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


# Informe 2
def reporte_ordenes_por_estado() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        cursor.execute('SELECT ordenes_trabajo.estado, COUNT(ordenes_trabajo.id) FROM ordenes_trabajo GROUP BY ordenes_trabajo.estado')

        estado_ordenes:list[tuple] = cursor.fetchall()

        for e in estado_ordenes:
            print(f"Estado: {e[0]}\nCantidad órdenes: {e[1]}\n")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


#Informe 3
def reporte_equipos_por_sector() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        cursor.execute('SELECT nombre_sector, COUNT(equipos.id) FROM sectores LEFT JOIN equipos ON sectores.id = equipos.sector_id GROUP BY sectores.id')

        equipos_sector:list[tuple] = cursor.fetchall()

        for e in equipos_sector:
            print(f"Sector: {e[0]}\nEquipos asociados: {e[1]}\n")
    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


#Informe 4

def reporte_ordenes_pendientes() -> None:
    conexion = obtener_conexion()
    print("Conexión exitosa")
    cursor = conexion.cursor()

    try:
        cursor.execute("SELECT codigo_unico, fecha_apertura, prioridad, mantenimiento, equipos.nombre_equipo, sectores.nombre_sector FROM ordenes_trabajo INNER JOIN equipos ON ordenes_trabajo.equipo_id = equipos.id INNER JOIN sectores ON sectores.id = equipos.sector_id WHERE ordenes_trabajo.estado = 'Pendiente'")

        pendientes:list[tuple] = cursor.fetchall()

        if pendientes:
            for p in pendientes:
                print(f"Código de orden: {p[0]}\nFecha de apertura: {p[1]}\nPrioridad: {p[2]}\nMantenimiento: {p[3]}\nNombre del equipo: {p[4]}\nSector: {p[5]}\n")
        else:
            print("No hay órdenes pendientes")

    except psycopg.Error as error:
        print(f"Ocurrió un error: {error}")

    finally:
        cursor.close()
        conexion.close()
        print("Conexión cerrada")


