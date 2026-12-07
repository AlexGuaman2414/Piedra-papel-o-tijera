import random

print("====================================")
print(" BIENVENIDO A PIEDRA, PAPEL O TIJERA")
print("====================================")

print("1. Piedra")
print("2. Papel")
print("3. Tijera")

jugador = int(input("Seleccione una opcion: "))

while jugador != 1 and jugador != 2 and jugador != 3:
    print("Opcion invalida. Intente nuevamente.")
    jugador = int(input("Ingrese una opcion valida: "))