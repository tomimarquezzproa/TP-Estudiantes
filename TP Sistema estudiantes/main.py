from gestor import *

lista_bd = []

while True:
    print("\n===== SISTEMA DE GESTION ESCOLAR =====")
    print("1. Crear estudiante")
    print("2. Listar estudiantes")
    print("3. Ingresar nota a un estudiante")
    print("4. Calcular promedio individual")
    print("5. Agregar materia a estudiante")
    print("6. Mostrar materias de un estudiante")
    print("7. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre: ")
        curso = input("Ingrese el curso: ")

        legajo = len(lista_bd) + 10000

        estudiante = crear_estudiante(legajo, nombre, curso)

        lista_bd.append(estudiante)

    elif opcion == "2":
        listar_estudiantes(lista_bd)

    elif opcion == "3":
        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id = int(input("Ingrese el ID del estudiante: "))

            if id >= 0 and id < len(lista_bd):
                nota = float(input("Ingrese la nota: "))

                lista_bd[id]["notas"].append(nota)

                print("Nota agregada correctamente.")
            else:
                print("ID incorrecto.")

    elif opcion == "4":
        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id = int(input("Ingrese el ID del estudiante: "))

            if id >= 0 and id < len(lista_bd):
                promedio = calcularPromedioLista(lista_bd[id]["notas"])

                print("El promedio es:", promedio)
            else:
                print("ID incorrecto.")

    elif opcion == "5":
        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id = int(input("Ingrese el ID del estudiante: "))

            if id >= 0 and id < len(lista_bd):
                materia = input("Ingrese el nombre de la materia: ")

                lista_bd[id]["materias"].append(materia)

                print("Materia agregada correctamente.")
            else:
                print("ID incorrecto.")

    elif opcion == "6":
        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id = int(input("Ingrese el ID del estudiante: "))

            if id >= 0 and id < len(lista_bd):
                print("Materias cursadas:")

                if len(lista_bd[id]["materias"]) == 0:
                    print("No tiene materias registradas.")
                else:
                    for materia in lista_bd[id]["materias"]:
                        print(materia)
            else:
                print("ID incorrecto.")

    elif opcion == "7":
        print("Programa finalizado.")
        break

    else:
        print("Opcion incorrecta.")
