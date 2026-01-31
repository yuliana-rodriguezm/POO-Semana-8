"""
Dashboard Bitácora personal
Materia: Programación Orientada a Objetos
Estudiante: Yuliana Rodríguez
Descripción: Este dashboard funciona como una bitácora personal de la Semana 8 de 
POO, donde registro de forma visual y progresiva los cambios realizados, los 
avances diarios y las decisiones tomadas durante el desarrollo del proyecto.
"""

import os
import subprocess
from datetime import datetime

def mostrar_codigo(ruta_script):
    # Asegúrate de que la ruta al script es absoluta
    ruta_script_absoluta = os.path.abspath(ruta_script)
    try:
        with open(ruta_script_absoluta, 'r') as archivo:
            codigo = archivo.read()
            print(f"\n--- Código de {ruta_script} ---\n")
            print(codigo)
            return codigo
    except FileNotFoundError:
        print("El archivo no se encontró.")
        return None
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")
        return None

def ejecutar_codigo(ruta_script):
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen(['cmd', '/k', 'python', ruta_script])
        else:  # Unix-based systems
            subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
    except Exception as e:
        print(f"Ocurrió un error al ejecutar el código: {e}")

# Cambio realizado: se refactorizó el dashboard para usar Programación Orientada a Objetos
class Dashboard:
    def __init__(self):
        # Cambio realizado: se centralizan las rutas y unidades como atributos de la clase
        self.ruta_base = os.path.dirname(__file__)
        self.unidades = {
            '1': 'Unidad 1',
            '2': 'Unidad 2'
        }

    def mostrar_menu(self):
        # Cambio realizado: se personaliza el dashboard como bitácora personal del estudiante
        while True:
            nombre = input("Ingresa tu nombre: ")
            print(f"\nBienvenida, {nombre}\n")

            print("\n==============================")
            print("     BITÁCORA PERSONAL POO")
            print("==============================")
            fecha_actual = datetime.now().strftime("%d/%m/%Y")
            print(f"Fecha: {fecha_actual}\n")

            print("Actividad realizada:")
            print("Cloné el repositorio del proyecto de Programación Orientada a Objetos")
            print("y realicé las primeras modificaciones en el Dashboard.\n")

            print("Aprendizaje:")
            print("Comprendí que el dashboard es una base general que puedo adaptar")
            print("a mi propio estilo sin cambiar toda su estructura.\n")

            print("Dificultades:")
            print("Al inicio tuve confusión con git init, pero entendí cómo funciona")
            print("un repositorio clonado.\n")

            # Mueve el menú principal dentro del bucle
            for key in self.unidades:
                print(f"{key} - {self.unidades[key]}")
            print("0 - Salir")

            eleccion_unidad = input("Elige una unidad o '0' para salir: ")
            
            if eleccion_unidad == '0':
                print("Saliendo del programa.")
                break
            elif eleccion_unidad in self.unidades:
                self.mostrar_sub_menu(os.path.join(self.ruta_base, self.unidades[eleccion_unidad]))
            else:
                print("Opción no válida. Por favor, intenta de nuevo.")

    # Función heredada del código base, adaptada al uso de la clase Dashboard
    def mostrar_sub_menu(self, ruta_unidad):
        sub_carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

        while True:
            print("\nSubmenú - Selecciona una subcarpeta")
            # Imprime las subcarpetas
            for i, carpeta in enumerate(sub_carpetas, start=1):
                print(f"{i} - {carpeta}")
            print("0 - Regresar al menú principal")

            eleccion_carpeta = input("Elige una subcarpeta o '0' para regresar: ")
            if eleccion_carpeta == '0':
                break
            else:
                try:
                    eleccion_carpeta = int(eleccion_carpeta) - 1
                    if 0 <= eleccion_carpeta < len(sub_carpetas):
                        self.mostrar_scripts(os.path.join(ruta_unidad, sub_carpetas[eleccion_carpeta]))
                    else:
                        print("Opción no válida. Por favor, intenta de nuevo.")
                except ValueError:
                    print("Opción no válida. Por favor, intenta de nuevo.")

    # Permite visualizar y ejecutar scripts desde el dashboard
    def mostrar_scripts(self, ruta_sub_carpeta):
        scripts = [f.name for f in os.scandir(ruta_sub_carpeta) if f.is_file() and f.name.endswith('.py')]

        while True:
            print("\nScripts - Selecciona un script para ver y ejecutar")
            # Imprime los scripts
            for i, script in enumerate(scripts, start=1):
                print(f"{i} - {script}")
            print("0 - Regresar al submenú anterior")
            print("9 - Regresar al menú principal")

            eleccion_script = input("Elige un script, '0' para regresar o '9' para ir al menú principal: ")
            if eleccion_script == '0':
                break
            elif eleccion_script == '9':
                return  # Regresar al menú principal
            else:
                try:
                    eleccion_script = int(eleccion_script) - 1
                    if 0 <= eleccion_script < len(scripts):
                        ruta_script = os.path.join(ruta_sub_carpeta, scripts[eleccion_script])
                        codigo = mostrar_codigo(ruta_script)
                        if codigo:
                            ejecutar = input("¿Desea ejecutar el script? (1: Sí, 0: No): ")
                            if ejecutar == '1':
                                ejecutar_codigo(ruta_script)
                            elif ejecutar == '0':
                                print("No se ejecutó el script.")
                            else:
                                print("Opción no válida. Regresando al menú de scripts.")
                            input("\nPresiona Enter para volver al menú de scripts.")
                    else:
                        print("Opción no válida. Por favor, intenta de nuevo.")
                except ValueError:
                    print("Opción no válida. Por favor, intenta de nuevo.")

# Ejecutar el dashboard
if __name__ == "__main__":
    dashboard = Dashboard()
    dashboard.mostrar_menu()
