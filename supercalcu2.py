num1=int
num2=int
numRep = int
pregunta = ""
operacion = ""
while pregunta != "exit":
    num1 = input("ingresa el primer numero: ")
    operacion = input("ingresa operacion deseada: ")
    num2 = input("ingresa el segundo numero: ")
    if operacion == "suma":
        print(num1 + num2)
    elif operacion == "resta":
        print(num1 - num2)
    elif operacion == "multiplicacion":
        print(num1 * num2)
    elif operacion == "division":
        print(num1 / num2)
