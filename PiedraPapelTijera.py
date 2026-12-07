import random

# Inicializacion de variables y contadores
partidasJugadas = 1
puntajeJugador = 0
puntajeComputadora = 0
empate = 0
continuar = 0

print("*********************************************")
print("Bienvenido al juego de piedra, papel o tijera")
print("*********************************************")


while continuar != 1:


    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    jugada = int(input("Digite el numero de su eleccion: "))

    # Validacion de la jugada
    while jugada != 1 and jugada != 2 and jugada != 3:
        print("Opcion invalida de juego")
        jugada = int(input("Digite el numero de su eleccion: "))

    # Mostrar la eleccion del jugador
    if jugada == 1:
        print("Jugador = Piedra")
    elif jugada == 2:
        print("Jugador = Papel")
    else:
        print("Jugador = Tijera")

    # Generar la eleccion aleatoria de la computadora
    computadora = random.randint(1, 3)

    print("Computadora:", computadora)

    # Mostrar la eleccion de la computadora
    if computadora == 1:
        print("Computadora: Piedra")
    elif computadora == 2:
        print("Computadora: Papel")
    else:
        print("Computadora: Tijera")

    # Determinar el resultado de la partida
    if jugada == computadora:
        print("Empate")
        empate = empate + 1

    elif ((jugada == 1 and computadora == 3) or
          (jugada == 2 and computadora == 1) or
          (jugada == 3 and computadora == 2)):

        print("Ganaste")
        puntajeJugador = puntajeJugador + 1

    else:
        print("Perdiste")
        puntajeComputadora = puntajeComputadora + 1

    # Incrementar el numero de partidas jugadas
    partidasJugadas = partidasJugadas + 1

    # Preguntar si desea volver a jugar
    print("Desea volver a jugar")
    print("Si = 0     No = 1")

    continuar = int(input("Seleccione una opcion: "))


