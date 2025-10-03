
nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")


while True:
    jugador1 = input("¡Hola " + nombre1 + "! ¿Qué eliges? ¿piedra, papel o tijeras?: ").lower()
    jugador2 = input("¡Hola " + nombre2 + "! ¿Qué eliges? ¿piedra, papel o tijeras?: ").lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado:", nombre1)
    else:
        print("Ha ganado:", nombre2)
        
    otra_ronda = input("¿Quieren jugar otra ronda? (si/no): ").lower()
    if otra_ronda == "si":
        continue
    elif otra_ronda == "no":
        print("¡Gracias por jugar!")
        break
    
    
    