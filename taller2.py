import os

# ==============================
#   TALLER 1 - VENTAS EN LISTA
# ==============================

ventas = []

def crear_venta():
    id = int(input("Ingrese ID de la venta: "))
    producto = input("Ingrese producto: ")
    cantidad = int(input("Ingrese cantidad: "))
    precio = float(input("Ingrese precio unitario: "))
    ventas.append([id, producto, cantidad, precio])
    print("✅ Venta registrada con éxito.\n")

def listar_ventas():
    if not ventas:
        print("⚠️ No hay ventas registradas.\n")
    else:
        print("📋 Listado de ventas:")
        for v in ventas:
            print(f"ID: {v[0]} | Producto: {v[1]} | Cantidad: {v[2]} | Precio: {v[3]}")
        print()

def buscar_venta():
    id = int(input("Ingrese ID a buscar: "))
    for v in ventas:
        if v[0] == id:
            print(f"✅ Venta encontrada: {v}\n")
            return
    print("❌ No existe esa venta.\n")

def modificar_venta():
    id = int(input("Ingrese ID de la venta a modificar: "))
    for v in ventas:
        if v[0] == id:
            v[1] = input("Nuevo producto: ")
            v[2] = int(input("Nueva cantidad: "))
            v[3] = float(input("Nuevo precio unitario: "))
            print("✅ Venta modificada.\n")
            return
    print("❌ No se encontró la venta.\n")

def eliminar_venta():
    id = int(input("Ingrese ID de la venta a eliminar: "))
    for v in ventas:
        if v[0] == id:
            ventas.remove(v)
            print("✅ Venta eliminada.\n")
            return
    print("❌ No existe esa venta.\n")

def calcular_totales():
    total = sum(v[2] * v[3] for v in ventas)
    print(f"💰 Ingreso total: {total}\n")

def menu_taller1():
    while True:
        print("=== MENÚ VENTAS ===")
        print("1. Crear nueva venta")
        print("2. Listar ventas")
        print("3. Buscar por ID")
        print("4. Modificar")
        print("5. Eliminar")
        print("6. Calcular totales")
        print("7. Volver al menú general")
        
        opcion = input("Seleccione opción: ")
        
        if opcion == "1": crear_venta()
        elif opcion == "2": listar_ventas()
        elif opcion == "3": buscar_venta()
        elif opcion == "4": modificar_venta()
        elif opcion == "5": eliminar_venta()
        elif opcion == "6": calcular_totales()
        elif opcion == "7": break
        else: print("⚠️ Opción no válida\n")


# ==============================
#   TALLER 2 - CLIENTES ARCHIVO
# ==============================

archivo = "clientes.txt"

def cargar_clientes():
    if not os.path.exists(archivo):
        return []
    with open(archivo, "r") as f:
        lineas = f.readlines()
    clientes = []
    for l in lineas:
        ced, nom, saldo = l.strip().split(",")
        clientes.append([ced, nom, float(saldo)])
    return clientes

def guardar_clientes(clientes):
    with open(archivo, "w") as f:
        for c in clientes:
            f.write(f"{c[0]},{c[1]},{c[2]}\n")

def consultar_saldo():
    clientes = cargar_clientes()
    nombre = input("Ingrese el nombre del cliente: ")
    for c in clientes:
        if c[1].lower() == nombre.lower():
            print(f"💳 Saldo de {c[1]}: {c[2]}\n")
            return
    print("❌ Cliente no encontrado.\n")

def clientes_mayores_50():
    clientes = cargar_clientes()
    mayores = [c for c in clientes if c[2] > 50]
    print(f"📊 Clientes con saldo mayor a 50: {len(mayores)}\n")

def ordenar_por_saldo():
    clientes = cargar_clientes()
    clientes.sort(key=lambda x: x[2])
    print("📋 Clientes ordenados por saldo:")
    for c in clientes:
        print(f"{c[1]} - {c[2]}")
    print()

def menu_taller2():
    while True:
        print("=== MENÚ CLIENTES ===")
        print("1. Consultar saldo por nombre")
        print("2. Contar clientes con saldo > 50")
        print("3. Listar clientes ordenados por saldo")
        print("4. Volver al menú general")
        
        opcion = input("Seleccione opción: ")
        
        if opcion == "1": consultar_saldo()
        elif opcion == "2": clientes_mayores_50()
        elif opcion == "3": ordenar_por_saldo()
        elif opcion == "4": break
        else: print("⚠️ Opción no válida\n")


# ==============================
#         MENÚ GENERAL
# ==============================

def menu_general():
    while True:
        print("=== MENÚ GENERAL ===")
        print("1. Taller 1 (Ventas)")
        print("2. Taller 2 (Clientes)")
        print("3. Salir")
        op = input("Seleccione opción: ")
        
        if op == "1": menu_taller1()
        elif op == "2": menu_taller2()
        elif op == "3":
            print("👋 Saliendo del programa...")
            break
        else: print("⚠️ Opción inválida\n")


# EJECUTAR PROGRAMA
menu_general()
