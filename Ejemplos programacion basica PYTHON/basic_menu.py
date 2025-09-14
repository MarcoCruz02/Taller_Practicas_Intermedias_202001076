# Menú del restaurante usando variables, condicionales, ciclos y match

print("Bienvenido al restaurante")
print("Menú:")
print("1. Hamburguesa - $8")
print("2. Pizza - $10")
print("3. Ensalada - $7")

# Variables
total = 0
pedido = ""

while True:
    opcion = input("Elige un número del menú (1-3) o 'q' para salir: ")

    if opcion == "q":
        break

    match opcion:
        case "1":
            total += 8
            pedido += "Hamburguesa, "
        case "2":
            total += 10
            pedido += "Pizza, "
        case "3":
            total += 7
            pedido += "Ensalada, "
        case _:
            print("Opción inválida")

print("\nResumen de tu pedido:")
print("Productos: " + pedido.strip(", "))
print("Total a pagar: $" + str(total))
print("¡Gracias por tu visita!")
