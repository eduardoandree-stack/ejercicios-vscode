class Empleado:
    # 1. Constructor para asignar valores iniciales
    def __init__(self, nombre: str, legajo: int, cargo: str, salario: float):
        # Usamos un guion bajo (_) para indicar que son atributos protegidos/privados
        self._nombre = nombre
        self._legajo = legajo
        self._cargo = cargo
        self._salario = salario

    # 2. Métodos públicos solicitados

    # Método para mostrar los datos del empleado
    def mostrar_datos(self):
        print("--- Datos del Empleado ---")
        print(f"Nombre: {self._nombre}")
        print(f"Legajo: {self._legajo}")
        print(f"Cargo: {self._cargo}")
        print(f"Salario: ${self._salario:.2f}")
        print("--------------------------")

    # Método para actualizar el salario
    def actualizar_salario(self, nuevo_salario: float):
        if nuevo_salario > 0:
            self._salario = nuevo_salario
            print("¡Salario actualizado con éxito!")
        else:
            print("Error: El salario debe ser mayor a cero.")

    # 3. Opcional: Getters y Setters (Implementados para el atributo 'cargo')

    @property
    def cargo(self) -> str:
        """Getter para el cargo."""
        return self._cargo

    @cargo.setter
    def cargo(self, nuevo_cargo: str):
        """Setter para el cargo con validación."""
        if nuevo_cargo and nuevo_cargo.strip():
            self._cargo = nuevo_cargo
        else:
            print("Error: El cargo no puede estar vacío.")


# --- Ejemplo de uso ---
if __name__ == "__main__":
    # Crear una instancia (objeto)
    emp = Empleado("Ana Gómez", 1024, "Desarrolladora", 2500.0)

    # Mostrar datos iniciales
    emp.mostrar_datos()

    # Actualizar salario
    emp.actualizar_salario(2800.50)
    
    # Intentar actualizar con salario inválido
    emp.actualizar_salario(-100)

    # Usar el Getter y Setter de 'cargo' (se accede como un atributo normal)
    print(f"Cargo actual recuperado con Getter: {emp.cargo}")
    
    emp.cargo = "Líder Técnica"  # Llama al Setter de forma transparente
    emp.cargo = "Tecnico Programador"           # Intento inválido (vacío)
    
    # Mostrar datos finales
    emp.mostrar_datos()
