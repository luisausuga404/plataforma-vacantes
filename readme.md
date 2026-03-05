# Plataforma de Vacantes Skillphere 

Aplicación de consola desarrollada en Python que permite a egresados
universitarios registrarse y postularse a vacantes laborales.

## Tecnologías usadas
- Python 3.8+
- Git y GitHub para control de versiones
- Entorno virtual de Python (venv)

## Requisitos Funcionales implementados

### 1. Menú interactivo con ciclo while
El programa usa un ciclo while True que mantiene el menú activo
hasta que el usuario elige la opción Salir.

### 2. Uso de Diccionarios y Listas
- Diccionario egresados: clave es el nombre, valor es la lista de vacantes
- Lista vacantes: contiene las vacantes disponibles

### 3. Funciones definidas con def
- registrar_egresado(): registra un nuevo egresado en el diccionario
- ver_vacantes(): muestra las vacantes disponibles
- postularse(): permite al egresado postularse a una vacante
- ver_postulaciones(): muestra las postulaciones de un egresado
- ver_todos(): muestra todos los egresados con sus postulaciones
- menu(): muestra las opciones del menú

## Estructura del proyecto

plataforma-vacantes/
├── main.py           → Script principal del programa
├── requirements.txt  → Lista de dependencias del proyecto
├── README.md         → Este archivo
├── .gitignore        → Archivos ignorados por Git
└── venv/             → Entorno virtual (no se sube a GitHub)

## Estructura del repositorio Git

El repositorio tiene 3 ramas:
- master: rama principal con el código final
- feature/vacantes: rama donde se desarrolló la función postularse
- feature/postulaciones: rama donde se desarrolló ver_postulaciones

## Cómo clonar y ejecutar el proyecto

### Paso 1 - Clonar el repositorio
git clone https://github.com/luisausuga404/plataforma-vacantes.git
cd plataforma-vacantes

### Paso 2 - Crear el entorno virtual
python -m venv venv

### Paso 3 - Activar el entorno virtual
venv\Scripts\activate

### Paso 4 - Instalar dependencias
pip install -r requirements.txt

### Paso 5 - Ejecutar el programa
python main.py

## Cómo usar el programa

Al ejecutar el programa aparece este menú:

  PLATAFORMA DE VACANTES
        SKILLPHERE
  1. Registrar Egresado
  2. Ver Vacantes Disponibles
  3. Postularse a una Vacante
  4. Ver mis Postulaciones
  5. Ver Todos los Egresados
  6. Salir

- Opción 1: Registra un nuevo egresado
- Opción 2: Muestra las vacantes disponibles
- Opción 3: Permite postularse a una vacante
- Opción 4: Muestra las postulaciones del egresado
- Opción 5: Muestra todos los egresados registrados
- Opción 6: Sale del programa

## Autor
Nombre: Luisa Fernanda Usuga Quintero
GitHub: https://github.com/luisausuga404/plataforma-vacantes.git