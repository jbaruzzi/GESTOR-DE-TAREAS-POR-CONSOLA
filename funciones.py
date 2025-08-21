# Módulos necesarios para el funcionamiento de las funciones
import datetime
import os
import sys

# Para que no me cree el archivo donde se guardan las tareas fuera de la carpeta donde tengo mi proyecto
# Dicho sea de paso que esto me echo una mano chatgpt, todavia no tengo conocimientos sobre os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)
RUTA_ARCHIVO = os.path.join(DATA_DIR, "TAREAS_GUARDADAS.txt")

# Estructura de cada nueva tarea
class NuevaTarea:
    def __init__(self, titulo, descripcion, estado="Empezado"):
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = estado
    
    #Devuelve el objeto en formato string para poder operarlo después
    def linea(self):
        return f"{self.titulo},{self.descripcion},{self.estado}"

# Para almacenar las tareas que agregue el usuario
tareas = []

# Simplemente para que sea más amigable a la vista el uso de la app
def limpiar_consola():
    #En Windows
    if os.name == "nt":
        os.system("cls")
    #Mac y Linux
    else:
        os.system("clear")

# Genera el menú principal
def menu_principal():
    print("--------------------------------------")
    print("GESTOR DE TAREAS")
    print("--------------------------------------")
    print("1. Agregar nueva tarea.")
    print("2. Eliminar tarea existente.")
    print("3. Estado actual de tareas.")
    print("4. Historial de tareas completadas.")
    print("5. Salir.")
    print("--------------------------------------")

# Carga todo el contenido del archivo a memoria para utilizarlo
def cargar_tareas():
    carga_tareas = []
    try: 
        with open(RUTA_ARCHIVO, "r", encoding="UTF-8") as archivo:
            for linea in archivo:
                partes = linea.strip().split(",")
                if len(partes) == 3:
                    tarea = NuevaTarea(partes[0], partes[1], partes[2])
                    carga_tareas.append(tarea)
    except FileNotFoundError:
        print("No se ha encontrado ningun archivo para realizar la carga de las tareas!")
    return carga_tareas

# Permite al usuario agregar una nueva tarea
def agregar_nueva_tarea():
    limpiar_consola()
    while True:
        titulo = input("Ingrese el nombre de la tarea: ")
        descripcion = input("Describa brevemente en que consiste la tarea: ")
        #Crea un nuevo objeto de la clase 
        tarea = NuevaTarea(titulo, descripcion)
        #Lo agrega a la lista de tareas
        tareas.append(tarea)
        print(f"{tarea.titulo} registrada correctamente.")

        continuar = input("Desea agregar más tareas? ").strip().lower()
        if continuar != "s":
            break

# Almacena las tareas en el archivo
def guardar_tareas():
    with open(RUTA_ARCHIVO, "w", encoding="UTF-8") as archivo:
        for tarea in tareas:
            archivo.write(tarea.linea() + "\n")

def eliminar_tarea():
    limpiar_consola()
    print("-------------------------------------------------------------------------------------")
    print("GESTOR DE TAREAS")
    print("-------------------------------------------------------------------------------------")
    print(
        "AVISO: La acción a realizarse a continuación no podrá ser desecha.\nSi por algún motivo se arrepiente deberá volver a ingresar la tarea de forma manual."
    )
    print("-------------------------------------------------------------------------------------")
    if tareas == []:
        print("No hay tareas para eliminar!")
    else:
        # Muestra por pantalla el nombre de todas las tareas en curso
        for tarea in tareas:
            print(f"{tarea.titulo}")
        eliminar_tarea = input("Ingrese el nombre de la tarea a eliminar: ")
        # Elimino la tarea en caso de que exista
        while True:
            for tarea in tareas:
                if tarea.titulo == eliminar_tarea:
                    tareas.remove(tarea)
                    print(f"La tarea {eliminar_tarea} ha sido borrada correctamente.")
                
                continuar = input("Desea seguir eliminando tareas?").strip().lower()
                if continuar != "s":
                    break
            else:
                print(f"No existe ninguna tarea llamada: {eliminar_tarea}")

            continuar = input("Desea seguir eliminando tareas?").strip().lower()
            if continuar != "s":
                break        
            else:
                eliminar_tarea()
    print("-------------------------------------------------------------------------------------")

def estado_actual_tareas():
    pass

def historial_tareas_completadas():
    pass

def salir():
    print("Se estan guardando los cambios...")
    guardar_tareas()
    print("Hasta la próxima...")
    sys.exit()

opciones_disponibles_menu = {
    "1": agregar_nueva_tarea,
    "2": eliminar_tarea,
    "3": estado_actual_tareas,
    "4": historial_tareas_completadas,
    "5": salir,
}
