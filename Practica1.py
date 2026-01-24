a = int(input("Ingresa el valor de a: "))
b = int(input("Ingresa el valor de b: "))

resultado = 0
contador = 0

while contador < b:
    resultado += a
    print(f"{a}+", end="")
    contador += 1

print("=", resultado)



