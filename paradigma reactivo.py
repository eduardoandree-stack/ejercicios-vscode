import time
import random

def detector_de_humo(evento_callback):
    print("Detector activado. Escuchando humo...")
    for _ in range(10):
        time.sleep(0.3)
        humo = random.choice([False, False, False, True])
        if humo:
            evento_callback()
            break

def alarma ():
    print("¡ALARMA! humo detectado.")

detector_de_humo(alarma)


