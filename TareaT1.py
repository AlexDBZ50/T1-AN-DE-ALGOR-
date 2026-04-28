class Puesto:
    def __init__(self, codigo, descripcion, area, plazas, sueldo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.area = area
        self.plazas = plazas
        self.sueldo = sueldo

puestos = []

def agrega():
    codigo = int(input("Codigo: "))
    for p in puestos:
        if p.codigo == codigo:
            print("Codigo repetido")
            return

    descripcion = input("Descripcion: ")
    if len(descripcion) < 3:
        print("Minimo 3 letras")
        return

    area = input("Area: ")
    if len(area) < 3:
        print("Minimo 3 letras")
        return

    for p in puestos:
        if p.descripcion == descripcion or p.area == area:
            print("Descripcion o area repetida")
            return

    plazas = int(input("Plazas: "))
    if plazas <= 0:
        print("Debe ser mayor a 0")
        return

    sueldo = float(input("Sueldo: "))
    if sueldo <= 0:
        print("Debe ser mayor a 0")
        return

    puestos.append(Puesto(codigo, descripcion, area, plazas, sueldo))
    print("Agregado")

def mostrar():
    if len(puestos) == 0:
        print("No hay datos")
        return
    for p in puestos:
        print(p.codigo, p.descripcion, p.area, p.plazas, p.sueldo)

def borrar():
    codigo = int(input("Codigo a borrar: "))

    for i in range(len(puestos)):
        for j in range(len(puestos)-1):
            if puestos[j].codigo < puestos[j+1].codigo:
                puestos[j], puestos[j+1] = puestos[j+1], puestos[j]

    for i in range(len(puestos)):
        if puestos[i].codigo == codigo:
            puestos.pop(i)
            print("Eliminado")
            return
    print("No encontrado")

def buscar_sueldo():
    for i in range(1, len(puestos)):
        aux = puestos[i]
        j = i - 1
        while j >= 0 and puestos[j].sueldo < aux.sueldo:
            puestos[j+1] = puestos[j]
            j -= 1
        puestos[j+1] = aux

    x = float(input("Sueldo: "))

    izq = 0
    der = len(puestos) - 1
    pos = -1

    while izq <= der:
        mid = (izq + der) // 2
        if puestos[mid].sueldo == x:
            pos = mid
            break
        elif puestos[mid].sueldo < x:
            der = mid - 1
        else:
            izq = mid + 1

    if pos == -1:
        print("No encontrado")
        return

    i = pos
    while i >= 0 and puestos[i].sueldo == x:
        i -= 1
    i += 1

    while i < len(puestos) and puestos[i].sueldo == x:
        p = puestos[i]
        print(p.codigo, p.descripcion, p.area, p.plazas, p.sueldo)
        i += 1

def contratar():
    dinero = float(input("Monto: "))

    for i in range(len(puestos)):
        max_i = i
        for j in range(i+1, len(puestos)):
            if puestos[j].plazas * puestos[j].sueldo > puestos[max_i].plazas * puestos[max_i].sueldo:
                max_i = j
        puestos[i], puestos[max_i] = puestos[max_i], puestos[i]

    total = 0
    for p in puestos:
        costo = p.plazas * p.sueldo
        if total + costo <= dinero:
            print(p.codigo, p.descripcion, "Total:", costo)
            total += costo
        else:
            break

while True:
    print("\n1 Agregar")
    print("2 Mostrar")
    print("3 Borrar")
    print("4 Buscar sueldo")
    print("5 Contratar")
    print("6 Salir")

    op = input("Opcion: ")

    if op == "1":
        agrega()
    elif op == "2":
        mostrar()
    elif op == "3":
        borrar()
    elif op == "4":
        buscar_sueldo()
    elif op == "5":
        contratar()
    elif op == "6":
        break
    else:
        print("Opcion invalida")