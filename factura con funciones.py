# Factura sencilla con catálogo de productos

from datetime import datetime


catalogo = {
    1: ("Pan", 1500),
    2: ("Leche", 3800),
    3: ("Arroz", 2500),
    4: ("Huevos (30u)", 12000),
    5: ("Aceite", 9500),
    6: ("Azúcar", 3200),
    7: ("Sal", 1200),
    8: ("Gaseosa 1.5L", 4500),
}


def mostrar_catalogo():
    print("\n=== CATÁLOGO DE PRODUCTOS ===")
    for codigo, (nombre, precio) in catalogo.items():
        print(f"{codigo}. {nombre:<15} - ${precio:,.0f}")
    print("=============================")

def calcular_total(productos):
    subtotal = sum(precio for _, precio in productos)
    iva = subtotal * 0.19
    total = subtotal + iva
    return subtotal, iva, total

def mostrar_factura(cliente, productos):
    print("\n" + "=" * 50)
    print("         FACTURA DE COMPRA")
    print("=" * 50)
    print(f"Cliente: {cliente}")
    print(f"Fecha:   {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("=" * 50)

    print("{:<20} {:>10}".format("Producto", "Precio"))
    print("-" * 50)
    for producto, precio in productos:
        print("{:<20} {:>10,.2f}".format(producto, precio))

    print("-" * 50)
    subtotal, iva, total = calcular_total(productos)
    print(f"Subtotal: {subtotal:>29,.2f}")
    print(f"IVA (19%): {iva:>28,.2f}")
    print(f"TOTAL: {total:>30,.2f}")
    print("=" * 50)


def factura():
    cliente = input("Ingrese el nombre del cliente: ")
    productos = []

    while True:
        mostrar_catalogo()
        try:
            codigo = int(input("Elige el número del producto (0 para terminar): "))
        except ValueError:
            print("❌ Error: debes ingresar un número válido.")
            continue

        if codigo == 0:
            break
        elif codigo in catalogo:
            productos.append(catalogo[codigo])
            print(f"✅ Producto '{catalogo[codigo][0]}' agregado a la factura.")
        else:
            print("❌ Opción inválida.")

    if productos:
        mostrar_factura(cliente, productos)
    else:
        print("No se ingresaron productos. Factura vacía.")


factura()
