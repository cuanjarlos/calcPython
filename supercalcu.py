import string

num1=int
num2=int
pregunta = ""
operacion = ""
while pregunta != "exit":
   
   num1 = int(input("Ingresa tu numero: "))
   num2 = int(input("Ingresa tu numero: "))
   operacion = input("Ingresa operacion deseada: ")

   if operacion == "suma":
        print(num1 + num2)
   elif operacion == "resta":
          print(num1 - num2)
   elif operacion == "multiplicacion":
          print(num1*num2)
   elif operacion == "division":
          print(num1/num2)
   pregunta = input("quieres seguir calculando¿? (exit para salir): ")