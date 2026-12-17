# Sistema de Gestión de Mantenimiento Industrial

Aplicación de consola desarrollada en Python y PostgreSQL para gestionar equipos industriales, sectores y órdenes de trabajo de mantenimiento.

El sistema permite registrar y administrar información, consultar datos y generar reportes para facilitar el seguimiento de las actividades de mantenimiento.

## Funcionalidades

### Gestión de equipos
- Registrar equipos industriales.
- Listar y consultar equipos.
- Modificar información de equipos.
- Eliminar equipos.

### Gestión de órdenes de trabajo
- Registrar órdenes de trabajo.
- Listar y consultar órdenes.
- Modificar órdenes existentes.
- Eliminar órdenes.
- Asignar y actualizar estados y prioridades de las órdenes de trabajo.

### Gestión de sectores
- Registrar sectores.
- Listar y consultar sectores.
- Modificar información de sectores.
- Eliminar sectores.

### Reportes
- Órdenes de trabajo por equipo.
- Cantidad de órdenes por estado.
- Equipos por sector.
- Órdenes pendientes de mantenimiento.

## Tecnologías utilizadas

- **Python 3.11:** desarrollo de la lógica de la aplicación.
- **PostgreSQL:** sistema de gestión de bases de datos relacional.
- **Psycopg 3:** conexión e interacción entre Python y PostgreSQL.
- **Git y GitHub:** control de versiones y publicación del proyecto.

## Estructura del proyecto

```text
practica_python_postgresql/
│
├── database/
│   ├── schema.sql
│   └── datos_iniciales.sql
│
├── gestion_mantenimiento/
│   ├── __init__.py
│   ├── conexion.py
│   ├── equipos.py
│   ├── ordenes_trabajo.py
│   ├── sectores.py
│   └── reportes.py
│
├── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

### Organización de los módulos

- `main.py`: contiene el menú principal y la navegación entre las distintas opciones.
- `conexion.py`: administra la conexión con PostgreSQL.
- `equipos.py`: contiene las operaciones de gestión de equipos.
- `ordenes_trabajo.py`: contiene las operaciones de gestión de órdenes de trabajo.
- `sectores.py`: contiene las operaciones de gestión de sectores.
- `reportes.py`: contiene las consultas y reportes del sistema.
- `database/schema.sql`: contiene la estructura de las tablas y sus relaciones.
- `database/datos_iniciales.sql`: contiene los datos de ejemplo para inicializar la base de datos.

## Instalación y ejecución

### Requisitos previos

- Python 3.11 o superior.
- PostgreSQL 18.
- Git.

### 1. Clonar el repositorio

```cmd
git clone https://github.com/SolitaMRSoftware/gestion-mantenimiento-industrial.git
cd gestion-mantenimiento-industrial
```

### 2. Crear y activar el entorno virtual

En Windows (CMD):

```cmd
python -m venv entorno_proyecto
entorno_proyecto\Scripts\activate
```

### 3. Instalar dependencias

```cmd
pip install -r requirements.txt
```

### 4. Crear la base de datos

Desde pgAdmin, crear una base de datos vacía con el siguiente nombre:

`gestion_mantenimiento_industrial`


### 5. Restaurar la estructura y los datos

Los siguientes comandos utilizan como ejemplo la ruta de instalación de PostgreSQL 18 en Windows. Si PostgreSQL está instalado en otra ubicación o versión, se debe adaptar la ruta de `psql.exe` según la instalación correspondiente.

Desde CMD, ubicado en la carpeta raíz del proyecto, ejecutar:

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -h localhost -p 5432 -U postgres -d gestion_mantenimiento_industrial -f "database\schema.sql"
```

Luego ejecutar:

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -h localhost -p 5432 -U postgres -d gestion_mantenimiento_industrial -f "database\datos_iniciales.sql"
```

Ingresar la contraseña del usuario de PostgreSQL cuando sea solicitada.

### 6. Configurar la contraseña de PostgreSQL

En Windows (CMD):

```cmd
set "DB_PASSWORD=tu_contraseña"
```

Esta variable debe configurarse en la misma ventana de CMD desde la que se ejecuta la aplicación. Si se cierra la terminal, será necesario configurarla nuevamente.

Reemplazar `tu_contraseña` por la contraseña del usuario de PostgreSQL.

### 7. Ejecutar la aplicación

```cmd
python main.py
```
