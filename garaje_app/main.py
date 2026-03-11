# main.py

import tkinter as tk
from ui.app_tkinter import AppGaraje

# Punto de inicio del programa
if __name__ == "__main__":

    # Crear ventana principal
    root = tk.Tk()

    # Crear la aplicación
    app = AppGaraje(root)

    # Ejecutar la interfaz
    root.mainloop()