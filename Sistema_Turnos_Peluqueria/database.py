
import sqlite3

# Nombre del archivo de la base de datos
DB_NAME = "turnos.db"


# Funcion para conectar con la base de datos
def conectar():
    conexion = sqlite3.connect(DB_NAME)
    return conexion


# Funcion para crear la tabla de turnos
def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS turnos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            telefono TEXT NOT NULL,
            servicio TEXT NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            UNIQUE(fecha, hora)
        )
    """)

    conexion.commit()
    conexion.close()


# Funcion para guardar un turno
def guardar_turno(cliente, telefono, servicio, fecha, hora):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO turnos (cliente, telefono, servicio, fecha, hora)
        VALUES (?, ?, ?, ?, ?)
    """, (cliente, telefono, servicio, fecha, hora))

    conexion.commit()
    conexion.close()


# Funcion para consultar todos los turnos
def obtener_turnos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT * FROM turnos
        ORDER BY fecha, hora
    """)

    turnos = cursor.fetchall()
    conexion.close()

    return turnos


# Funcion para eliminar un turno
def eliminar_turno(id_turno):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM turnos WHERE id = ?
    """, (id_turno,))

    conexion.commit()
    conexion.close()
