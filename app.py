# Modulos, funciones y constantes
from funciones import menu_principal, opciones_disponibles_menu, cargar_tareas, tareas

# Bloque principal de la aplicación
def app():
    tareas_guardadas = cargar_tareas()
    tareas.extend(tareas_guardadas)

    while True:
        menu_principal()
        opcion_usuario = input("Ingrese el número correspondiente a la opción deseada: ").strip()
        accion_usuario = opciones_disponibles_menu.get(opcion_usuario)
        if accion_usuario:
            accion_usuario()
        else:
            print("Ingrese una opción válida!")

# Ejecuta la app
app()