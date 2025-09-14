# Mini sistema de pedidos de restaurante

# Menú con precios
menu = {
    "1": {"nombre": "Hamburguesa", "precio": 8},
    "2": {"nombre": "Pizza", "precio": 10},
    "3": {"nombre": "Ensalada", "precio": 7},
    "4": {"nombre": "Bebida", "precio": 3}
}

# Lista para guardar pedidos
pedido_actual = []

# Función para mostrar el menú
def mostrar_menu():
    print("\nMenú del Restaurante")
    for clave, item in menu.items():
        print(f"{clave}. {item['nombre']} - ${item['precio']}")

# Función para mostrar el pedido actual
def mostrar_pedido():
    if not pedido_actual:
        print("No has pedido nada aún.")
    else:
        print("\nTu pedido actual:")
        total = 0
        for i, item in enumerate(pedido_actual, 1):
            print(f"{i}. {item['nombre']} - ${item['precio']}")
            total += item["precio"]
        print(f"Total: ${total}")

# Función para eliminar un ítem del pedido
def eliminar_item():
    mostrar_pedido()
    if pedido_actual:
        try:
            indice = int(input("Ingresa el número del ítem que quieres eliminar: "))
            if 1 <= indice <= len(pedido_actual):
                eliminado = pedido_actual.pop(indice - 1)
                print(f"{eliminado['nombre']} fue eliminado del pedido.")
            else:
                print("Número inválido.")
        except ValueError:
            print("Entrada no válida.")

# Bucle principal
while True:
    print("\n¿Qué deseas hacer?")
    print("1. Ver menú")
    print("2. Agregar al pedido")
    print("3. Ver pedido actual")
    print("4. Eliminar un ítem")
    print("5. Finalizar pedido")
    print("6. Salir")

    opcion = input("Ingresa una opción (1-6): ")

    match opcion:
        case "1":
            mostrar_menu()
        case "2":
            mostrar_menu()
            eleccion = input("Elige un número del menú: ")
            if eleccion in menu:
                pedido_actual.append(menu[eleccion])
                print(f"{menu[eleccion]['nombre']} agregado al pedido.")
            else:
                print("Opción no válida.")
        case "3":
            mostrar_pedido()
        case "4":
            eliminar_item()
        case "5":
            mostrar_pedido()
            print("Pedido finalizado. ¡Gracias por tu compra!")
            break
        case "6":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        case _:
            print("Opción inválida. Reintenta.")
