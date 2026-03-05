
egresados = {}

vacantes = [
    "Desarrollador Web",
    "Analista de Datos",
    "Diseñador UX/UI",
    "Ingeniero de Software",
    "Administrador de Redes"
]

def registrar_egresado(egresados):
    nombre = input("Nombre del egresado: ")
    if nombre in egresados:
        print("Ya existe ese egresado.")
    else:
        egresados[nombre] = []
        print("Egresado registrado exitosamente.")

def ver_vacantes(vacantes):
    print("VACANTES DISPONIBLES:")
    for i, vacante in enumerate(vacantes):
        print(" ", i + 1, "-", vacante)

def postularse(egresados, vacantes):
    if not egresados:
        print("No hay egresados registrados.")
        return
    nombre = input("Nombre del egresado: ")
    if nombre not in egresados:
        print("Ese egresado no existe.")
        return
    ver_vacantes(vacantes)
    opcion = int(input("Elige el número de la vacante: "))
    if opcion < 1 or opcion > len(vacantes):
        print("Opción inválida.")
        return
    vacante = vacantes[opcion - 1]
    if vacante in egresados[nombre]:
        print("Ya estás postulado a esa vacante.")
    else:
        egresados[nombre].append(vacante)
        print("Postulación exitosa a:", vacante)
        print("buena suerte en tu proceso de seleccion.")


def ver_postulaciones(egresados):
    if not egresados:
        print("No hay egresados registrados.")
        return
    nombre = input("Nombre del egresado: ")
    if nombre not in egresados:
        print("Ese egresado no existe.")
        return
    postulaciones = egresados[nombre]
    if not postulaciones:
        print("Ese egresado no tiene postulaciones.")
        return
    print("Egresado:", nombre)
    print("Postulaciones:")
    for vacante in postulaciones:
        print(" -", vacante)


def ver_todos(egresados):
    if not egresados:
        print("No hay egresados registrados.")
        return
    print("TODOS LOS EGRESADOS:")
    for nombre, postulaciones in egresados.items():
        print("Egresado:", nombre)
        print("Postulaciones:", postulaciones)

def menu():
    print("  PLATAFORMA DE VACANTES SKILLPHERE")
    print("  1. Registrar Egresado")
    print("  2. Ver Vacantes Disponibles")
    print("  3. Postularse a una Vacante")
    print("  4. Ver mis Postulaciones")
    print("  5. Ver Todos los Egresados")
    print("  6. Salir")

if __name__ == "__main__":
    print("Bienvenido a la Plataforma de Vacantes SKILLPHERE")

    while True:
        menu()
        opcion = input("  Elige una opción: ")

        if opcion == "1":
            registrar_egresado(egresados)
        elif opcion == "2":
            ver_vacantes(vacantes)
        elif opcion == "3":
            postularse(egresados, vacantes)
        elif opcion == "4":
            ver_postulaciones(egresados)
        elif opcion == "5":
            ver_todos(egresados)
        elif opcion == "6":
            print("Hasta luego!")
            break
        else:
            print("Opción inválida.")
