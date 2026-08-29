while opcion != 3:

    print("  MENÚ ")
    print("1. Calculadora")
    print("2. Conversor de temperatura")
    print("3. Salir")

    opcion = int(input("Elige una opción (1-3): "))

    if opcion == 1:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        operacion = input("Elige operación (+, -, *, /): ")

        if operacion == "+":
            resultado = num1 + num2

        elif operacion == "-":
            resultado = num1 - num2

        elif operacion == "*":
            resultado = num1 * num2

        elif operacion == "/":
            if num2 != 0:
                resultado = num1 / num2
            else:
                print("Error: no se puede dividir entre cero")
                resultado = None

        else:
            print("Operación no válida")
            resultado = None

        if resultado is not None:
            print("Resultado:", resultado)

    elif opcion == 2:
        print("CONVERSOR DE TEMPERATURA")
        print("1. Celsius a Fahrenheit")
        print("2. Fahrenheit a Celsius")

        tipo = int(input("Elige una opción: "))

        if tipo == 1:
            celsius = float(input("Ingresa temperatura en °C: "))
            fahrenheit = (celsius * 9/5) + 32
            print("Resultado:", fahrenheit, "°F")

        elif tipo == 2:
            fahrenheit = float(input("Ingresa temperatura en °F: "))
            celsius = (fahrenheit - 32) * 5/9
            print("Resultado:", celsius, "°C")

        else:
            print("Opción inválida")

    elif opcion == 3:
        print("Saliendo...")

        break
    else:
        print("Opción inválida")