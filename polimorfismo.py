class Vehiculo:
    def iniciar_motor(self):
        # Método base (puede lanzar un error si se quiere hacer abstracto)
        pass

class Auto(Vehiculo):
    def iniciar_motor(self):
        return "🚗 Motor del auto iniciado. Chequeando sistemas de seguridad y cinturones."

class Motocicleta(Vehiculo):
    def iniciar_motor(self):
        return "🏍️ Motor de la moto iniciado. Luces encendidas automáticamente."

# --- Demostración del Polimorfismo ---

# Creamos una lista con diferentes tipos de vehículos
mis_vehiculos = [Auto(), Motocicleta()]

# Iteramos la lista llamando al mismo método en cada objeto
for vehiculo in mis_vehiculos:
    print(vehiculo.iniciar_motor())