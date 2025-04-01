# 🏆 Auction System

Este programa implementa un **sistema de subasta** en Python, donde múltiples usuarios pueden realizar **pujas** y el ofertante con la puja más alta se lleva el premio.

## 🚀 Características
- Permite múltiples participantes en la subasta.
- Registra nombres y montos de puja en un diccionario.
- Evalúa y muestra automáticamente el mayor postor.
- Manejo de entrada de usuario para evitar errores de tipeo.
- Interfaz interactiva basada en consola.

## 🔧 Instalación
Para ejecutar el programa en tu máquina local, sigue estos pasos:

1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/tu-usuario/auction-system.git
Acceder al directorio:

bash
cd auction-system
Ejecutar el programa:

bash
python auction.py
📝 Uso
Los usuarios ingresan su nombre y puja.

Se pregunta si hay otro participante. Si es así, el ciclo continúa.

Una vez finalizada la subasta, el programa calcula y muestra al ganador con la puja más alta.

Ejemplo de ejecución:

Write your name:
> Martin
Tip your bid:
> 500
There are someone else for bidding? Type 'yes' or 'no'
> yes

Write your name:
> Lucia
Tip your bid:
> 700
There are someone else for bidding? Type 'yes' or 'no'
> no

Highest bid:
Name: Lucia
Bid: 700
📌 Contribuciones
Si deseas mejorar el código o agregar características, sigue estos pasos:

Realiza un fork del repositorio.

Crea una rama para tu modificación:

bash
git checkout -b mejora-subasta
Sube tus cambios y envía un pull request
