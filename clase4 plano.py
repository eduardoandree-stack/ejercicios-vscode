class Departamento:
    def _init_(self,
               modelo: str,
               numero_depto: int,
               n_banos: int,
               bodega: bool,
               metros2: float,
               n_dormitorios: int,
               estacionamiento: bool,
               precio_uf: float):

        self.banos = n_banos
        self.modelo = modelo
        self.bodega = bodega
        self.metros2 = metros2
        self.dormitorios = n_dormitorios
        self.estacionamiento = estacionamiento

        self ._ precio = precio_uf
        self ._ nr_depto = numero_depto

def mostrar_informacion(self) -> None:
print(f"Modelo: {self.modelo}")
print(f"Numero de departamento: {self ._ nr_depto}")
print(f"Dormitorios: {self.dormitorios}")
print(f"Baños: {self.banos}")
print(f"Superficie: {self.metros2} m2")
print(f"Bodega: {'Si' if self.bodega else 'No'}")
print(f"Estacionamiento: {'Si' if self.estacionamiento else 'No'}")

def tiene_estacionamiento(self) -> bool:
return self.estacionamiento

def convertir_a_clp(self, valor_uf_actual: float) -> float:
return self ._ precio_uf * valor_uf_actual

def obtener_numero_depto(self) -> int:
return self ._ nr_depto