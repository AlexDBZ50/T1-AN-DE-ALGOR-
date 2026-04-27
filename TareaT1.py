class Puesto_de_Trabajo():
    def __init__(self, codigo="", descripcion ="",area_solicitante="",plazas_requeridas=0,sueldo=0.0):
        self.codigo = codigo
        self.descripcion = descripcion
        self.area_solicitante = area_solicitante
        self.plazas_requeridas = plazas_requeridas
        self.sueldo = sueldo

    def __str__(self):
        return f"{self.codigo} - {self.descripcion} - {self.area_solicitante} - {self.plazas_requeridas} - S/({self.sueldo})"
    
    def __repr__(self):
        return self.__str__()


def AgregarPuesto(lista, puesto):
    if len(puesto.codigo) < 3 or len(puesto.descripcion) < 3 or len(puesto.area_solicitante) < 3:
        print("Texto minimo 3 caracteres")
        return False
    
    if puesto.plazas_requeridas <= 0 or puesto.sueldo <= 0:
        print("Numeros deben ser mayores a 0")
        return False
    
    for p in lista:
        if p.codigo == puesto.codigo or p.descripcion == puesto.descripcion or p.area_solicitante == puesto.area_solicitante:
            print("Duplicado")
            return False
    
    lista.append(puesto)
    return True


def MostrarPuestos(lista):
    if len(lista) == 0:
        print("Lista vacia")
    else:
        for p in lista:
            print(p)


def OrdenarBurbuja(lista):
    n = len(lista)
    for i in range(n-1):
        for j in range(n-i-1):
            if lista[j].codigo < lista[j+1].codigo:
                lista[j], lista[j+1] = lista[j+1], lista[j]


def OrdenarInsercion(lista):
    for i in range(1, len(lista)):
        key = lista[i]
        j = i-1
        while j >= 0 and key.sueldo > lista[j].sueldo:
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = key


def OrdenarSeleccionTotal(lista):
    n = len(lista)
    for i in range(n-1):
        posmay = i
        for j in range(i+1, n):
            t1 = lista[j].plazas_requeridas * lista[j].sueldo
            t2 = lista[posmay].plazas_requeridas * lista[posmay].sueldo
            if t1 > t2:
                posmay = j
        lista[i], lista[posmay] = lista[posmay], lista[i]


def BuscarSueldo(lista):
    OrdenarInsercion(lista)

    x = float(input("Ingrese sueldo: "))

    izq = 0
    der = len(lista) - 1
    pos = -1

    while izq <= der:
        mid = (izq + der) // 2
        if lista[mid].sueldo == x:
            pos = mid
            break
        elif lista[mid].sueldo < x:
            der = mid - 1
        else:
            izq = mid + 1

    if pos == -1:
        print("No encontrado")
        return

    i = pos
    while i >= 0 and lista[i].sueldo == x:
        i -= 1
    i += 1

    while i < len(lista) and lista[i].sueldo == x:
        print(lista[i])
        i += 1


def PuestosAContratar(lista):
    OrdenarSeleccionTotal(lista)

    monto = float(input("Monto total: "))
    suma = 0

    for p in lista:
        total = p.plazas_requeridas * p.sueldo
        if suma + total <= monto:
            print(p, "Total:", total)
            suma += total
        else:
            break


lista = []

while True:
    print("\n1. Agregar")
    print("2. Mostrar")
    print("3. Borrar")
    print("4. Buscar sueldo")
    print("5. Contratar")
    print("6. Salir")

    opcion = int(input("Opcion: "))

    if opcion == 1:
        codigo = input("Codigo: ")
        descripcion = input("Descripcion: ")
        area = input("Area: ")
        plazas = int(input("Plazas: "))
        sueldo = float(input("Sueldo: "))

        p = Puesto_de_Trabajo(codigo, descripcion, area, plazas, sueldo)

        if AgregarPuesto(lista, p):
            print("Agregado")

    elif opcion == 2:
        MostrarPuestos(lista)

    elif opcion == 3:
        OrdenarBurbuja(lista)
        cod = input("Codigo a eliminar: ")
        for i in range(len(lista)):
            if lista[i].codigo == cod:
                del lista[i]
                print("Eliminado")
                break

    elif opcion == 4:
        BuscarSueldo(lista)

    elif opcion == 5:
        PuestosAContratar(lista)

    elif opcion == 6:
        break