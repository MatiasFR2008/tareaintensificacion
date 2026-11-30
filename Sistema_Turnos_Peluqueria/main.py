
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import sqlite3

import database


# CREAR LA VENTANA PRINCIPAL
ventana = tk.Tk()
ventana.title("Sistema de Turnos - Peluqueria")
ventana.geometry("850x600")
ventana.resizable(False, False)


# TITULO
titulo = tk.Label(
    ventana,
    text="SISTEMA DE TURNOS",
    font=("Arial", 20, "bold")
)
titulo.pack(pady=15)


# FORMULARIO
formulario = tk.Frame(ventana)
formulario.pack(pady=10)


# CAMPO CLIENTE
tk.Label(formulario, text="Nombre del cliente:").grid(
    row=0, column=0, padx=10, pady=8, sticky="w"
)

entrada_cliente = tk.Entry(formulario, width=30)
entrada_cliente.grid(row=0, column=1, padx=10, pady=8)


# CAMPO TELEFONO
tk.Label(formulario, text="Telefono:").grid(
    row=1, column=0, padx=10, pady=8, sticky="w"
)

entrada_telefono = tk.Entry(formulario, width=30)
entrada_telefono.grid(row=1, column=1, padx=10, pady=8)


# CAMPO SERVICIO
tk.Label(formulario, text="Servicio:").grid(
    row=2, column=0, padx=10, pady=8, sticky="w"
)

entrada_servicio = ttk.Combobox(
    formulario,
    values=["Corte", "Lavado", "Corte y lavado", "Peinado"],
    width=27,
    state="readonly"
)
entrada_servicio.grid(row=2, column=1, padx=10, pady=8)


# CAMPO FECHA
tk.Label(formulario, text="Fecha (DD/MM/AAAA):").grid(
    row=3, column=0, padx=10, pady=8, sticky="w"
)

entrada_fecha = tk.Entry(formulario, width=30)
entrada_fecha.grid(row=3, column=1, padx=10, pady=8)


# CAMPO HORA
tk.Label(formulario, text="Hora (HH:MM):").grid(
    row=4, column=0, padx=10, pady=8, sticky="w"
)

entrada_hora = tk.Entry(formulario, width=30)
entrada_hora.grid(row=4, column=1, padx=10, pady=8)


# TABLA PARA MOSTRAR LOS TURNOS
columnas = ("ID", "Cliente", "Telefono", "Servicio", "Fecha", "Hora")

tabla = ttk.Treeview(
    ventana,
    columns=columnas,
    show="headings",
    height=12
)

for columna in columnas:
    tabla.heading(columna, text=columna)
    tabla.column(columna, width=125, anchor="center")

tabla.pack(pady=15)


# FUNCION PARA LIMPIAR LOS CAMPOS
def limpiar_campos():
    entrada_cliente.delete(0, tk.END)
    entrada_telefono.delete(0, tk.END)
    entrada_servicio.set("")
    entrada_fecha.delete(0, tk.END)
    entrada_hora.delete(0, tk.END)


# FUNCION PARA ACTUALIZAR LA TABLA
def actualizar_tabla():
    # Borrar los datos anteriores de la tabla visual
    for fila in tabla.get_children():
        tabla.delete(fila)

    # Consultar los turnos de la base de datos
    turnos = database.obtener_turnos()

    # Mostrar cada turno en la ventana
    for turno in turnos:
        tabla.insert("", tk.END, values=turno)


# FUNCION PARA GUARDAR UN TURNO
def guardar():

    cliente = entrada_cliente.get().strip()
    telefono = entrada_telefono.get().strip()
    servicio = entrada_servicio.get()
    fecha = entrada_fecha.get().strip()
    hora = entrada_hora.get().strip()

    # VERIFICAR QUE NO HAYA CAMPOS VACIOS
    if not cliente or not telefono or not servicio or not fecha or not hora:
        messagebox.showwarning(
            "Atencion",
            "Complete todos los campos."
        )
        return

    # VERIFICAR EL FORMATO DE LA FECHA Y LA HORA
    try:
        fecha_objeto = datetime.strptime(fecha, "%d/%m/%Y")
        hora_objeto = datetime.strptime(hora, "%H:%M")

        fecha_bd = fecha_objeto.strftime("%Y-%m-%d")
        hora_bd = hora_objeto.strftime("%H:%M")

    except ValueError:
        messagebox.showerror(
            "Error",
            "La fecha debe ser DD/MM/AAAA y la hora HH:MM."
        )
        return

    # GUARDAR EL TURNO EN LA BASE DE DATOS
    try:
        database.guardar_turno(
            cliente,
            telefono,
            servicio,
            fecha_bd,
            hora_bd
        )

        messagebox.showinfo(
            "Exito",
            "El turno se guardo correctamente."
        )

        limpiar_campos()
        actualizar_tabla()

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Error",
            "Ese horario ya esta reservado."
        )


# FUNCION PARA ELIMINAR UN TURNO
def eliminar():

    seleccionado = tabla.selection()

    if not seleccionado:
        messagebox.showwarning(
            "Atencion",
            "Seleccione un turno de la tabla."
        )
        return

    confirmar = messagebox.askyesno(
        "Confirmar",
        "¿Desea eliminar el turno seleccionado?"
    )

    if confirmar:
        datos = tabla.item(seleccionado[0], "values")
        id_turno = datos[0]

        database.eliminar_turno(id_turno)

        messagebox.showinfo(
            "Exito",
            "El turno fue eliminado."
        )

        actualizar_tabla()


# BOTONES
boton_guardar = tk.Button(
    ventana,
    text="Guardar turno",
    width=18,
    command=guardar,
    bg="#4CAF50",
    fg="white"
)
boton_guardar.pack(pady=5)


boton_eliminar = tk.Button(
    ventana,
    text="Eliminar turno seleccionado",
    width=25,
    command=eliminar,
    bg="#E53935",
    fg="white"
)
boton_eliminar.pack(pady=5)


boton_limpiar = tk.Button(
    ventana,
    text="Limpiar campos",
    width=18,
    command=limpiar_campos
)
boton_limpiar.pack(pady=5)


# INICIAR LA BASE DE DATOS Y MOSTRAR LOS TURNOS
database.crear_tabla()
actualizar_tabla()


# MANTENER ABIERTA LA VENTANA
ventana.mainloop()
