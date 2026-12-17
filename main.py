from gestion_mantenimiento.equipos import listar_equipos
from gestion_mantenimiento.equipos import buscar_equipos
from gestion_mantenimiento.equipos import ingresar_equipo
from gestion_mantenimiento.equipos import modificar_equipo
from gestion_mantenimiento.equipos import eliminar_equipo

from gestion_mantenimiento.ordenes_trabajo import listar_ordenes
from gestion_mantenimiento.ordenes_trabajo import buscar_orden
from gestion_mantenimiento.ordenes_trabajo import ingresar_orden
from gestion_mantenimiento.ordenes_trabajo import modificar_orden
from gestion_mantenimiento.ordenes_trabajo import eliminar_orden

from gestion_mantenimiento.sectores import listar_sectores
from gestion_mantenimiento.sectores import buscar_sector
from gestion_mantenimiento.sectores import ingresar_sector
from gestion_mantenimiento.sectores import modificar_sector
from gestion_mantenimiento.sectores import eliminar_sector

from gestion_mantenimiento.reportes import reporte_ordenes_por_equipo
from gestion_mantenimiento.reportes import reporte_ordenes_por_estado
from gestion_mantenimiento.reportes import reporte_equipos_por_sector
from gestion_mantenimiento.reportes import reporte_ordenes_pendientes


def menu_equipos() -> None:
    while True:
        print("\nGESTIÓN DE EQUIPOS: ")
        print("1.Listar equipos")
        print("2.Buscar equipo")
        print("3.Ingresar equipo")
        print("4.Modificar equipo")
        print("5.Eliminar equipo")
        print("0.Volver al menú principal")
        print("-" * 45)

        opcion:str = input("Ingrese opción:")
        if opcion == "1":
            listar_equipos()
        elif opcion == "2":
            buscar_equipos()
        elif opcion == "3":
            ingresar_equipo()
        elif opcion == "4":
            modificar_equipo()
        elif opcion == "5":
            eliminar_equipo()
        elif opcion == "0":
            print("Volver al menú principal")
            break
        else:
            print("Opción inválida. Intente nuevamente")

def menu_ordenes() -> None:
    while True:
        print("\nGESTIÓN DE ÓRDENES DE TRABAJO: ")
        print("1.Listar ordenes")
        print("2.Buscar orden")
        print("3.Ingresar orden")
        print("4.Modificar orden")
        print("5.Eliminar orden")
        print("0.Volver al menú principal")
        print("-" * 45)

        opcion:str = input("Ingrese opción:")
        if opcion == "1":
            listar_ordenes()
        elif opcion == "2":
            buscar_orden()
        elif opcion == "3":
            ingresar_orden()
        elif opcion == "4":
            modificar_orden()
        elif opcion == "5":
            eliminar_orden()
        elif opcion == "0":
            print("Volver al menú principal")
            break
        else:
            print("Opción inválida. Intente nuevamente")

def menu_sectores() -> None:
    while True:
        print("\nGESTIÓN DE SECTORES: ")
        print("1.Listar sectores")
        print("2.Buscar sector")
        print("3.Ingresar sector")
        print("4.Modificar sector")
        print("5.Eliminar sector")
        print("0.Volver al menú principal")
        print("-" * 45)

        opcion:str = input("Ingrese opción:")
        if opcion == "1":
            listar_sectores()
        elif opcion == "2":
            buscar_sector()
        elif opcion == "3":
            ingresar_sector()
        elif opcion == "4":
            modificar_sector()
        elif opcion == "5":
            eliminar_sector()
        elif opcion == "0":
            print("Volver al menú principal")
            break
        else:
            print("Opción inválida. Intente nuevamente")

def menu_reportes() -> None:
    while True:
        print("\nREPORTES: ")
        print("1. Órdenes de trabajo por equipo")
        print("2. Órdenes de trabajo por estado")
        print("3. Equipos por sector")
        print("4. Órdenes pendientes de mantenimiento")
        print("0. Volver al menú principal")
        print("-" * 45)

        opcion:str = input("Ingrese una opción:")
        if opcion == "1":
            reporte_ordenes_por_equipo()
        elif opcion == "2":
            reporte_ordenes_por_estado()
        elif opcion == "3":
            reporte_equipos_por_sector()
        elif opcion == "4":
            reporte_ordenes_pendientes()
        elif opcion == "0":
            print("Volver al menú principal")
            break
        else:
            print("Opción inválida. Intente nuevamente")


def menu() -> None:
    while True:
        print("=" * 45)
        print("\nSISTEMA DE GESTIÓN DE MANTENIMIENTO\nMENÚ PRINCIPAL: ")
        print("=" *45)
        print("1. Gestión de equipos")
        print("2. Gestión de órdenes de trabajo")
        print("3. Gestión de sectores")
        print("4. Reportes")
        print("0. Salir")
        print("-" * 45)

        opcion:str = input("Seleccione una opción: ")
        if opcion == "1":
            menu_equipos()
        elif opcion == "2":
            menu_ordenes()
        elif opcion == "3":
            menu_sectores()
        elif opcion == "4":
            menu_reportes()
        elif opcion == "0":
            print("Cerrando el sistema")
            break
        else:
            print("Opción inválida. Intente nuevamente")

if __name__ == "__main__":
    menu()

