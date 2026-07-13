
nombre1 = input("Hola Jugador1! Cual es tu nombre? ")
nombre2 = input("Hola Jugador2! Cual es tu nombre? ")

jugador1= input("Hola " + nombre1 + "! Elige piedra papel o tijera: ")
jugador2= input("Hola " + nombre2 + "! Elige piedra papel o tijera: ")

condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijera" and jugador2 == "papel"


if jugador1 == jugador2:
    print("Empate!")
elif condicion1 or condicion2 or condicion3:
    print(nombre1 + ", ganaste!")
else: 
    print(nombre2 + " ganaste!")
