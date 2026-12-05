
import random
import os

# Códigos Textos
# --------------
Negrita = "\033[1m"
Blanco = "\033[1;90m"
Rojo = "\033[31m"
Verde = "\033[32m"
Amarillo = "\033[33m"
RESET = "\033[0m"

def color_linea(linea):
    if "Jugador gana" in linea or "El croupier se ha pasado" in linea:
        return Verde
    elif "Croupier gana" in linea or "Te has pasado" in linea:
        return Rojo
    elif "Empate" in linea:
        return Amarillo
    return RESET
# --------------

# Historial
# --------------
directorio_actual = os.path.dirname(os.path.abspath(__file__))
ruta_historial = os.path.join(directorio_actual, "partidas.txt")

partidas = []
try:
    with open(ruta_historial, "r", encoding="utf-8") as archivo: #lee el archivo partidas.txt y guarda cada línea en la lista partidas
        for linea in archivo:
            partidas.append(linea.strip())
except FileNotFoundError:
    pass

def guardar_partida(resultado):
    try: 
        with open(ruta_historial, "r", encoding="utf-8") as archivo:
            numero = len(archivo.readlines()) + 1 
    except FileNotFoundError: 
        numero = 1 
    with open(ruta_historial, "a", encoding="utf-8") as archivo: #abre el archivo partidas.txt en modo append y escribe el resultado de la partida
        archivo.write(f"{numero}. {resultado}\n")
def mostrar_historial():
    try:
        with open(ruta_historial, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            print(f"{Amarillo}Partidas registradas en el historial:{RESET}")
            if not lineas:
                print(f"{Rojo}No hay partidas registradas en el historial.{RESET}")
            else:
                for linea in lineas:
                    linea = linea.strip()
                    print(f"{color_linea(linea)}{linea}{RESET}")
        input(f"\n{Amarillo}Presiona Enter para continuar...{RESET}")
        os.system('cls' if os.name == 'nt' else 'clear')
    except FileNotFoundError:
        print(f"{Rojo}No hay partidas registradas en el historial.{RESET}")
def borrar_historial():
    
    with open(ruta_historial, "w", encoding="utf-8") as archivo: #abre el archivo partidas.txt en modo write y borra todo su contenido
        archivo.write("")
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{Amarillo}Historial borrado.{RESET}")

# --------------
#CLASES#
class Carta:
    def __init__(self, palo, valor):
        self.palo = palo
        self.valor = valor
        if valor in ("J", "Q", "K"):
            self.puntos = 10
        elif valor == ("A"):
            self.puntos = 11    
        else:
            self.puntos = int(self.valor)
#FUNCIONES#

#Baraja#
def crear_baraja():
   baraja = []
   palos = ['♥', '♦', '♣', '♠']
   valores = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
   for palo in palos:
        for valor in valores:
            baraja.append(Carta(palo, valor))
   random.shuffle(baraja)
   return baraja
def inicio():
    baraja = crear_baraja()
    mano_jugador = [baraja.pop(), baraja.pop()]
    mano_croupier = [baraja.pop(), baraja.pop()]
    return baraja, mano_jugador, mano_croupier
def mostrar_mano(mano, player=True):
    if player:
        print(f"{Verde}\nMano del jugador:{RESET}")
        for carta in mano:
                print(f"{carta.valor}{carta.palo}", end=" ")
        print(f"{Verde}Puntos del jugador: {calcular_puntos(mano)}{RESET}")
    else:
        print(f"{Rojo}\nMano del croupier:{RESET}")
        for carta in mano:
                print(f"{carta.valor}{carta.palo}", end=" ")
        print(f"{Rojo}Puntos del croupier: {calcular_puntos(mano)}{RESET}")
def mostrar_mano_1(mano):
    primera = mano[0]
    print(f"{Rojo}\nMano del croupier:{RESET}")
    print(f"{primera.valor}{primera.palo} [?]", end=" ")
    print(f"{Rojo}Puntos del croupier: {calcular_puntos([primera])} + ?{RESET}")
def calcular_puntos(mano):
    puntos = sum(carta.puntos for carta in mano)
    ases = sum(1 for carta in mano if carta.valor == "A")
    while puntos > 21 and ases:
        puntos -= 10
        ases -= 1
    return puntos
#Acciones#
def determinar_ganador(mano_jugador, mano_croupier):
    puntos_jugador = calcular_puntos(mano_jugador)
    puntos_croupier = calcular_puntos(mano_croupier)

    if puntos_jugador > 21:
        return "Pierdes"
    elif puntos_croupier > 21:
        return "Ganas"
    elif puntos_jugador > puntos_croupier:
        return "Jugador gana"
    elif puntos_jugador < puntos_croupier:
        return "Croupier gana"
    else:
        return "Empate"
def pedir_carta(baraja, mano_jugador, mano_croupier):
    mano_jugador.append(baraja.pop())

    if calcular_puntos(mano_jugador) > 21:
        mostrar_mano(mano_jugador, player=True)
        return determinar_ganador(mano_jugador, mano_croupier)
    
    mostrar_mano(mano_jugador, player=True)
    mostrar_mano_1(mano_croupier)
    return None
def plantarse(baraja, mano_jugador, mano_croupier):
    print(f"{Amarillo}Te has plantado.{RESET}")
    while calcular_puntos(mano_croupier) < 17:
        print(f"{Amarillo}El croupier pide carta.{RESET}")
        mano_croupier.append(baraja.pop())
    return determinar_ganador(mano_jugador, mano_croupier)

#UI#
def menu():
    print(f"{Amarillo}1. Jugar{RESET}")
    print(f"{Amarillo}2. Ver historial{RESET}")
    print(f"{Amarillo}3. Borrar historial{RESET}")
    print(f"{Amarillo}4. Salir{RESET}")

    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        return "jugar"
    elif opcion == "2":
        mostrar_historial()
    elif opcion == "3":
        borrar_historial()
    elif opcion == "4":
        print(f"{Rojo}Gracias por jugar. ¡Hasta luego!{RESET}")
        return "salir"
    else:
        print(f"{Rojo}Opción no válida. Intente nuevamente.{RESET}")
    return None
def menu_juego(baraja, mano_jugador, mano_croupier):
    print(f"\n \n{Blanco}Que quieres hacer?{RESET}")
    print(f"{Amarillo}1. Pedir carta{RESET}")
    print(f"{Amarillo}2. Plantarse{RESET}")
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        return pedir_carta(baraja, mano_jugador, mano_croupier)
    elif opcion == "2":
        return plantarse(baraja, mano_jugador, mano_croupier)
    else:
        print(f"{Rojo}Opción no válida. Intente nuevamente.{RESET}")
        return None
def main():
    while True:
        accion = menu()
        if accion:
            return accion
def terminar_partida(ganador, mano_jugador, mano_croupier):
    mostrar_mano(mano_croupier, player=False)
    pj = calcular_puntos(mano_jugador)
    pc = calcular_puntos(mano_croupier)
    datos = f"puntos jugador: {pj} - puntos croupier: {pc}"

    if ganador == "Jugador gana":
        print(f"\n{Verde}¡Felicidades! Te quedaste mas cerca de 21. Has ganado.{RESET}")
        guardar_partida(f"Jugador gana, {datos}")
    elif ganador == "Croupier gana":
        print(f"\n{Rojo}Lo siento. El croupier se ha quedado mas cerca de 21. Has perdido.{RESET}")
        guardar_partida(f"Croupier gana, {datos}")
    elif ganador == "Empate":
        print(f"\n{Amarillo}¡Es un empate!{RESET}")
        guardar_partida(f"Empate, {datos}")
    elif ganador == "Pierdes":
        print(f"\n{Rojo}Lo siento, te has pasado de 21. Has perdido.{RESET}")
        guardar_partida(f"Te has pasado de 21, {datos}")
    elif ganador == "Ganas":
        print(f"\n{Verde}¡Felicidades! El croupier se ha pasado de 21. Has ganado.{RESET}")
        guardar_partida(f"El croupier se ha pasado de 21, {datos}")

#Juego#
def jugar():
    while True:
        if main() == "salir":
            break

        ganador = None
        final = False

        print(f"{Negrita}\nBienvenido al juego de Blackjack{RESET}")
        baraja, mano_jugador, mano_croupier = inicio()
        mostrar_mano(mano_jugador, player=True)
        mostrar_mano_1(mano_croupier)

        if calcular_puntos(mano_jugador) == 21 or calcular_puntos(mano_croupier) == 21:
            ganador = determinar_ganador(mano_jugador, mano_croupier)
            final = True

        while not final:
            ganador = menu_juego(baraja, mano_jugador, mano_croupier)
            if ganador:
                final = True

        terminar_partida(ganador, mano_jugador, mano_croupier)

        input(f"{Amarillo}Presiona Enter para volver al menú...{RESET}")
        os.system('cls' if os.name == 'nt' else 'clear')
if __name__ == "__main__":
    jugar()

