print("==================================")
print("        MI CALCULADORA            ")
print("==================================")

while True:
    print("")
    print("¿Qué operación dseas realizar?")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicar")
    print("4. División")
    print("5. Potencia")
    print("6. Radiación")
    print("-----------------------------")
    
    opcion = input("Elige una opcion: ")
    
    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 =int("num1")
        num2 = input("Ingresa el segundo número: ")
        print("El resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numro: ")
        num2 = int(num2)
        print("el resultado e la resta es:",num1-num2)

    elif opcion == "3":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        num2 = int(num2)
        print("el resultado de la multiplicacion es:",num1*num2)
        
    elif opcion == "4":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la multiplicacion es:",num1/num2)

    elif opcion == "5":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")  
        num2 = int(num2)
        print("el resultado de la multiplicacion es:",num1**num2)

    elif opcion == "6":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")  
        num2 = int(num2)
        print("el resultado de la multiplicacion es:",num1**(1/num2))