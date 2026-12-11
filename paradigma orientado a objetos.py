from dataclasses import dataclass
from typing import List

@dataclass
class libro:
    paginas: int
    anio: int
    editorial: str
    contenido: str

    def buscar_palabra(self, palabra: str) -> bool:
        palabra = self.contenido.lower().split()
        return palabra.lower() in palabra

libro = libro(
    paginas=600,
    anio=2013,
    editorial="Oxford"
    contenido="Este contenido incluye varias palabras importantes..."
)

libro.buscar_palabra("palabras")