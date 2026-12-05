# 🃏 Blackjack CLI en Python

¡Bienvenido a mi juego de Blackjack! Es un juego de cartas por consola donde juegas contra el croupier e intentas acercarte a 21 sin pasarte. Es la evolución de mi primera versión, rehecha con una estructura más limpia y sin variables globales.

## ✨ Características Principales

- 🎴 **Baraja real de 52 cartas:** Se crea y se baraja en cada partida, sin cartas repetidas.
- 🎩 **Croupier automático:** Al plantarte, el croupier pide carta hasta llegar a 17 o más.
- 🙈 **Carta oculta:** Solo ves la primera carta del croupier hasta que termina la ronda.
- ♠️ **Blackjack natural:** Si alguien recibe 21 en el reparto inicial, la partida termina al instante.
- 🅰️ **Ases inteligentes:** Los ases valen 11 u 1 automáticamente según te convenga.
- 📜 **Historial persistente:** Cada partida se guarda en `partidas.txt` con su resultado y los puntos de ambos.
- 🎨 **Interfaz con colores:** Victorias en verde, derrotas en rojo y empates en amarillo, tanto en el juego como en el historial.

## 🛠️ Tecnologías Utilizadas

- **Python 3.x**
- Librerías nativas de Python: `random`, `os`
- No necesita instalar nada externo.

## 🎮 Cómo se juega

1. Recibes dos cartas y ves una del croupier.
2. Elige **Pedir carta** o **Plantarte**.
3. Si te pasas de 21, pierdes.
4. Si te plantas, juega el croupier y gana quien se quede más cerca de 21.

## 🚀 Instalación y Uso

1. **Descarga el proyecto directamente en tu Escritorio:**

   - **En Windows (PowerShell o CMD):**
     ```bash
     cd "$env:USERPROFILE\Desktop"
     git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
     cd TU_REPOSITORIO
     ```

   - **En Mac o Linux:**
     ```bash
     cd ~/Desktop
     git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
     cd TU_REPOSITORIO
     ```

2. **Ejecuta el programa:**
   ```bash
   python blackjackv2.py
   ```

## 📂 Estructura

- `blackjackv2.py`: código principal del juego.
- `partidas.txt`: se crea automáticamente al terminar la primera partida.
