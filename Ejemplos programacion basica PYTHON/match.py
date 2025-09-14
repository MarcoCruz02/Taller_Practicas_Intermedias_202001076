# Selección usando match-case

opcion = input("Elige una opción (a, b, c): ")

match opcion:
    case "a":
        print("Elegiste la opción A")
    case "b":
        print("Elegiste la opción B")
    case "c":
        print("Elegiste la opción C")
    case _:
        print("Opción no válida")
