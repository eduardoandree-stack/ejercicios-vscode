class Persona:
    def obtener_dni(self):
        print("obtener DNI Padre")

class Estudiante(Persona):
    def __init__(self, nombre, identificacion, curso):
        self.nombre = nombre
        self.identificacion = identificacion
        self.curso = curso
        self.notas = []

    def obtener_promedio(self):
        if not self.notas:
            print(f"el estudiante {self.nombre} no tiene notas registradas.")
            return 0
        
        promedio = sum(self.notas) / len(self.notas)
        print(f"el promedio de {self.nombre} es: {promedio:.2f}")
        return promedio

    def obtener_dni(self):
        super().obtener_dni()
        print("obtener dni de la clase hija")

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def mostrar_notas(self):
        print(f"\nel estudiante {self.nombre} obtuvo las siguientes notas:")
        for contador, nota in enumerate(self.notas, start=1):
            print(f"En la API-{contador} obtuvo una nota: {nota}")


estudiante1 = Estudiante("Pedro Lopez", "123456", "Programacion")
estudiante1.agregar_nota(4)
estudiante1.agregar_nota(5)
estudiante1.agregar_nota(6)
estudiante1.obtener_promedio()

estudiante2 = Estudiante("Eduardo Andree", "789999", "Programacion")
estudiante2.agregar_nota(7)
estudiante2.agregar_nota(7)
estudiante2.agregar_nota(7)
estudiante2.obtener_promedio()


estudiante1.mostrar_notas()
estudiante2.mostrar_notas()


estudiante2.obtener_dni()
