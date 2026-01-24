import os

while True:
   
    print("""***CALCULADORA*** 
          1. Sumar
          2. Restar
          3.Multiplicar
          4.Dividir
          5.Salir
          """)
    
    opcion = int(input("Elige una opcion: "))

    if opcion==5:
        print("Saliendo...")
        break

    num1=float(input("Ingrese el primer numero: "))
    num2=float(input("Ingrese el segundo numero: "))

    if opcion==1:
        print("Resultado:",num1+num2)

    elif opcion==2:
        print("Resultado:",num1-num2)

    elif opcion==3:
        print("Resultado:",num1*num2)
    
    elif opcion==4:
            if num2 != 0:
                print("Resultado:",num1/num2)
            else:
                print("No se puede dividir entre cero")
    else:
        print("Opcion no valida")
    os.system("pause")
    os.system("cls")