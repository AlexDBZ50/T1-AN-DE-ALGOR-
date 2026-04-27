class Puesto:
    def __init__(self, codigo, descripcion, area, plazas, sueldo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.area = area
        self.plazas = plazas
        self.sueldo = sueldo

# Lista principal
puestos = []

# VALIDACIONES
def validar_string(texto):
    return len(texto) >= 3

def validar_numero(num):
    return num > 0


# 1. Agregar Puesto
def agrega_puesto():
    print("\n--- AGREGAR PUESTO ---")

    codigo = int(input("Codigo: "))

    # Validar duplicados
    for p in puestos:
        if p.codigo == codigo:
            print("Error: Codigo repetido")
            return

    descripcion = input("Descripcion: ")
    if not validar_string(descripcion):
        print("Error: minimo 3 letras")
        return

    area = input("Area solicitante: ")
    if not validar_string(area):
        print("Error: minimo 3 letras")
        return

    # Validar duplicados descripcion o area
    for p in puestos:
        if p.descripcion == descripcion or p.area == area:
            print("Error: descripcion o area repetida")
            return

    plazas = int(input("Plazas requeridas: "))
    if not validar_numero(plazas):
        print("Error: debe ser mayor a 0")
        return

    sueldo = float(input("Sueldo: "))
    if not validar_numero(sueldo):
        print("Error: debe ser mayor a 0")
        return

    nuevo = Puesto(codigo, descripcion, area, plazas, sueldo)
    puestos.append(nuevo)
    print("Puesto agregado correctamente")


# 2. Mostrar todo
def mostrar_todo():
    print("\n--- LISTA DE PUESTOS ---")
    if len(puestos) == 0:
        print("No hay datos")
        return

    for p in puestos:
        print(p.codigo, p.descripcion, p.area, p.plazas, p.sueldo)


# 3. Borrar puesto
def borra_puesto():
    print("\n--- BORRAR PUESTO ---")
    codigo = int(input("Ingrese codigo: "))

    # Orden burbuja (mayor a menor)
    for i in range(len(puestos)):
        for j in range(len(puestos)-1):
            if puestos[j].codigo < puestos[j+1].codigo:
                puestos[j], puestos[j+1] = puestos[j+1], puestos[j]

    # Busqueda lineal
    for i in range(len(puestos)):
        if puestos[i].codigo == codigo:
            puestos.pop(i)
            print("Eliminado")
            return

    print("No encontrado")


# 4. Buscar por sueldo
def busca_sueldo():
    print("\n--- BUSCAR POR SUELDO ---")

    # Orden insercion (mayor a menor)
    for i in range(1, len(puestos)):
        aux = puestos[i]
        j = i - 1
        while j >= 0 and puestos[j].sueldo < aux.sueldo:
            puestos[j+1] = puestos[j]
            j -= 1
        puestos[j+1] = aux

    buscar = float(input("Ingrese sueldo: "))

    # Busqueda binaria
    izq = 0
    der = len(puestos) - 1
    encontrado = -1

    while izq <= der:
        mid = (izq + der) // 2
        if puestos[mid].sueldo == buscar:
            encontrado = mid
            break
        elif puestos[mid].sueldo < buscar:
            der = mid - 1
        else:
            izq = mid + 1

    if encontrado == -1:
        print("No encontrado")
        return

    # Mostrar todos los iguales
    i = encontrado
    while i >= 0 and puestos[i].sueldo == buscar:
        i -= 1

    i += 1
    while i < len(puestos) and puestos[i].sueldo == buscar:
        p = puestos[i]
        print(p.codigo, p.descripcion, p.area, p.plazas, p.sueldo)
        i += 1


# 5. Puestos a contratar
def puestos_a_contratar():
    print("\n--- PUESTOS A CONTRATAR ---")

    presupuesto = float(input("Monto total: "))

    # Orden seleccion (mayor a menor segun total)
    for i in range(len(puestos)):
        max_i = i
        for j in range(i+1, len(puestos)):
            total_j = puestos[j].plazas * puestos[j].sueldo
            total_max = puestos[max_i].plazas * puestos[max_i].sueldo
            if total_j > total_max:
                max_i = j
        puestos[i], puestos[max_i] = puestos[max_i], puestos[i]

    suma = 0
    for p in puestos:
        total = p.plazas * p.sueldo
        if suma + total <= presupuesto:
            print(p.codigo, p.descripcion, p.area, "Total:", total)
            suma += total
        else:
            break


# MENU
def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Agregar Puesto")
        print("2. Mostrar Todo")
        print("3. Borrar Puesto")
        print("4. Buscar por Sueldo")
        print("5. Puestos a Contratar")
        print("6. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            agrega_puesto()
        elif opcion == "2":
            mostrar_todo()
        elif opcion == "3":
            borra_puesto()
        elif opcion == "4":
            busca_sueldo()
        elif opcion == "5":
            puestos_a_contratar()
        elif opcion == "6":
            print("Fin del programa")
            break
        else:
            print("Opcion invalida")


# Ejecutar
menu()