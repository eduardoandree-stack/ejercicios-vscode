import os

def recorrer_con_walk(ruta_inicial):
    # os.walk recorre de forma automática todos los niveles de carpetas
    for carpeta_actual, subcarpetas, archivos in os.walk(ruta_inicial):
        print(f"📁 Carpeta: {carpeta_actual}")
        
        for archivo in archivos:
            print(f"  📄 Archivo: {archivo}")

# Uso:
# recorrer_con_walk("tu_ruta_aqui")
