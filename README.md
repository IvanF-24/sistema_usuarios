# Sistema de Gestión de Usuarios

Proyecto desarrollado en Python para demostrar el uso de:

- Entornos virtuales
- Gestión de dependencias
- Variables de entorno
- Modularización
- Manejo de excepciones

## Crear entorno virtual

```bash
python -m venv venv
```
![alt text](images/image.png)

## Activar entorno virtual

```bash
venv\Scripts\activate
```
![alt text](images/image-1.png)

## Instalar dependencias

```bash
pip install -r requirements.txt
```
![alt text](images/image-2.png)
![alt text](images/image-3.png)

## Ejecutar proyecto

```bash
python main.py
```
![alt text](images/image-4.png)
![alt text](images/image-5.png)
![alt text](images/image-6.png)

## Estructura del proyecto

### usuarios

- gestor.py
- validaciones.py

### config

- settings.py

## Explicación de la estructura modular del proyecto

El proyecto fue organizado siguiendo una estructura modular para separar responsabilidades y facilitar el mantenimiento del código.

```txt
sistema_usuarios/
│
├── app/
│   ├── usuarios/
│   │   ├── gestor.py
│   │   └── validaciones.py
│   │
│   └── config/
│       └── settings.py
│
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

### main.py

Es el punto de entrada de la aplicación. Contiene el menú principal y coordina la interacción con el usuario, utilizando las funciones definidas en los módulos del proyecto.

### app/config/settings.py

Se encarga de cargar y gestionar las variables de entorno definidas en el archivo `.env` mediante la librería `python-dotenv`.

Variables utilizadas:

- APP_NAME
- APP_VERSION
- ADMIN_USER

### app/usuarios/gestor.py

Contiene la lógica principal de gestión de usuarios:

- Registrar usuarios.
- Listar usuarios registrados.
- Buscar usuarios por nombre.

Este módulo centraliza todas las operaciones relacionadas con los usuarios.

### app/usuarios/validaciones.py

Contiene las funciones de validación de datos de entrada:

- Validación de nombres vacíos.
- Validación de edades válidas.

Su propósito es garantizar que la información ingresada por el usuario sea correcta antes de ser procesada.

### Archivos __init__.py

Permiten que las carpetas sean reconocidas por Python como paquetes, facilitando la importación de módulos entre las diferentes partes del proyecto.

### .env

Almacena variables de configuración que pueden cambiar según el entorno de ejecución, evitando escribir valores sensibles directamente en el código.

### .env.example

Sirve como plantilla para indicar qué variables de entorno son necesarias para ejecutar el proyecto.

### requirements.txt

Contiene el listado de dependencias necesarias para ejecutar el sistema, permitiendo instalarlas fácilmente mediante:

```bash
pip install -r requirements.txt
```

## Beneficios de la modularización

La modularización permite:

- Separar responsabilidades dentro del proyecto.
- Facilitar el mantenimiento del código.
- Mejorar la reutilización de funciones.
- Hacer más sencilla la detección y corrección de errores.
- Escalar el proyecto agregando nuevas funcionalidades sin afectar otras partes del sistema.


## Video Reflexion
https://youtu.be/qEgK4QEApV8

