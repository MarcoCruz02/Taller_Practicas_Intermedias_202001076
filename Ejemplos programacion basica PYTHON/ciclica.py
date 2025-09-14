# Bucle for
print("Contando con for:")
for i in range(1, 6):
    print(i)

# Bucle while
print("\nContando con while:")
i = 1
while i <= 5:
    print(i)
    i += 1

# Nota: Python **no tiene** bucle do-while nativo, pero se puede simular:
print("\nSimulación de do-while:")
i = 1
while True:
    print(i)
    i += 1
    if i > 5:
        break
