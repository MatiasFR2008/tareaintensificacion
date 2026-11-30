
# Sistema de Turnos - Peluquería

## Descripción
Este proyecto consiste en un sistema de gestión de turnos para una peluquería, desarrollado como trabajo práctico integrador.

El programa permite registrar clientes, reservar turnos, consultar los turnos guardados y eliminar reservas cuando sea necesario.

## Tecnologías utilizadas
- **Python:** lenguaje de programación utilizado para desarrollar el sistema.
- **Tkinter:** biblioteca utilizada para crear la interfaz gráfica.
- **SQLite:** base de datos utilizada para almacenar los turnos.
- **Visual Studio Code:** entorno utilizado para programar.
- **Cline:** extensión utilizada como asistencia durante el desarrollo.
- **GitHub:** plataforma utilizada para guardar y compartir el proyecto.

## Funcionalidades
- Registrar un nuevo turno.
- Ingresar nombre y teléfono del cliente.
- Seleccionar el servicio solicitado.
- Indicar fecha y horario.
- Consultar los turnos registrados.
- Eliminar un turno seleccionado.
- Evitar que dos clientes reserven el mismo horario.
- Conservar los datos aunque se cierre el programa.

## Estructura del proyecto

- `main.py`: contiene la ventana principal, los botones y las funciones del sistema.
- `database.py`: contiene las funciones para conectar, crear, guardar, consultar y eliminar datos de la base de datos.
- `turnos.db`: archivo donde se almacenan los turnos registrados. Se crea automáticamente al ejecutar el programa.

## Cómo ejecutar el programa

1. Tener Python instalado en la computadora.
2. Descargar o clonar este repositorio.
3. Abrir la carpeta del proyecto en Visual Studio Code.
4. Ejecutar el siguiente comando en la terminal:

```bash
python main.py
```

No es necesario instalar SQLite por separado, ya que se utiliza el módulo `sqlite3` incluido en Python.

## Funcionamiento de la base de datos

La base de datos utiliza una tabla llamada `turnos`, que almacena los siguientes datos:

- ID del turno.
- Nombre del cliente.
- Teléfono.
- Servicio solicitado.
- Fecha.
- Hora.

## Autor

Trabajo práctico realizado por:

Nombre y apellido: Matias Ferreira Racanelli; Alejo Gomez

Curso: 7mo 3ra

Año: 2026
