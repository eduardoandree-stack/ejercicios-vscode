class Estudiante:
    def __init__(self, nombre, identificacion, curso):
        self.nombre = nombre
        self.identificacion = identificacion
        self.curso = curso
        self.notas = []
        
    def agregar_nota(self, nota):
        self.notas.append(nota)
            
    def mostrar_notas(self):
        contador = 1
        print(f"el estudiante {self.nombre} obtuvo las siguientes notas:")
        for nota in self.notas:
            print(f"En la API-{contador}, obtuvo: {nota}")
            contador += 1
                
estudiante1 = Estudiante("Pedro lopez", "123456", "Programacion")
estudiante1.agregar_nota(4)
estudiante1.agregar_nota(5)
estudiante1.agregar_nota(6)

estudiante2 = Estudiante("Eduardo Andree", "789999", "Programacion")
estudiante2.agregar_nota(7)
estudiante2.agregar_nota(7)
estudiante2.agregar_nota(7)

estudiante1.mostrar_notas()
estudiante2.mostrar_notas()





                

                
            






        