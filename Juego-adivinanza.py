
import random


numero_secreto = random.randint(1, 51) #Porque el 101 no se incluye
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinanza!")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input ("introduce un número del 1 al 50: ")    
    numero = int(entrada)
    if numero == numero_secreto:
        print("¡Felicidades! ¡Has adivinado el número secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")  

    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
    print(f"Lo siento, has agotado tus intentos. El número secreto era {numero_secreto}.")


