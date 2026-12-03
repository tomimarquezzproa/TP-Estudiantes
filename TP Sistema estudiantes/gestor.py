
def crear_estudiante(legajo, nombre, curso):
    estudiante = {
        "legajo": legajo,
        "nombre": nombre,
        "curso": curso,
        "notas": [],
        "materias": []
    }

    print("Estudiante creado:")
    print(estudiante)

    return estudiante


def listar_estudiantes(lista):
    if len(lista) == 0:
        print("No hay estudiantes registrados.")
    else:
        for estudiante in lista:
            mostrar_diccionario(estudiante)


def listar_nombres(lista):
    if len(lista) == 0:
        print("No hay estudiantes registrados.")
    else:
        for i in range(len(lista)):
            print(i, "-", lista[i]["nombre"])


def mostrar_diccionario(dic):
    print("\nLegajo:", dic["legajo"])
    print("Nombre:", dic["nombre"])
    print("Curso:", dic["curso"])

    if len(dic["notas"]) == 0:
        print("No tiene notas cargadas.")
    else:
        print("Notas:", dic["notas"])

    if len(dic["materias"]) == 0:
        print("No tiene materias cargadas.")
    else:
        print("Materias:", dic["materias"])


def calcularPromedioLista(lista):
    if len(lista) == 0:
        print("El estudiante no tiene notas.")
        return 0

    suma = 0

    for nota in lista:
        suma = suma + nota

    promedio = suma / len(lista)

    return promedio
