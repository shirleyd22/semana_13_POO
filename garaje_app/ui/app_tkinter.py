#importamos tkinter para crear la interfaz grafica
import tkinter as tk
#importamos las clases del proyecto
from servicios.garaje_servicio import GarajeServicio
from modelos.vehiculo import Vehiculo

#clase que representa la aplicacion grafica
class AppGaraje:
    #constructor de la app
    def __init__(self, root):
        #guardamos la ventana principal
        self.root = root
        #titulo de la ventana
        self.root.title("Garaje")
        #creamos el servicio que manejara los vehiculos
        self.servicio = GarajeServicio()

        #titulo
        titulo = tk.Label(self.root, text="Garaje")
        titulo.pack(pady=10)
        #campo placa
        tk.Label(root, text = "placa").pack()
        self.entrada_placa = tk.Entry(root)
        self.entrada_placa.pack()
        #campo marca
        tk.Label(root, text = "marca").pack()
        self.entrada_marca = tk.Entry(root)
        self.entrada_marca.pack()
        #campo modelo
        tk.Label(root, text = "modelo").pack()
        self.entrada_modelo = tk.Entry(root)
        self.entrada_modelo.pack()
        #campo propietario
        tk.Label(root, text = "propietario").pack()
        self.entrada_propietario = tk.Entry(root)
        self.entrada_propietario.pack()

        #boton agregar
        boton_agregar = tk.Button (
            root,
            text = "agregar vehiculo",
            command = self.agregar_vehiculo
        )
        boton_agregar.pack(pady=5)
        #boton limpiar
        boton_limpiar = tk.Button(
            root,
            text = "limpiar",
            command= self.limpiar_campos
        )
        boton_limpiar.pack(pady=5)
        #lista de vehiculos

        tk.Label(root, text = "vehiculos registrados").pack(pady=10)
        #listbox para mostrar los vehiculos
        self.lista_vehiculos = tk.Listbox(root, width=50)
        self.lista_vehiculos.pack()
    #funcion para agregar vehiculos
    def agregar_vehiculo(self):
        #obtenemos los datos escritos por el usuario
        placa = self.entrada_placa.get()
        marca = self.entrada_marca.get()
        modelo = self.entrada_modelo.get()
        propietario = self.entrada_propietario.get()
        #creamos un objeto vehiculo
        vehiculo = Vehiculo(placa, marca, modelo, propietario)
        #lo guardamos usando el servicio
        self.servicio.agregar_vehiculo(vehiculo)
        #lo mostramos en la lista de la interfaz
        self.lista_vehiculos.insert(tk.END, str(vehiculo))
        #limpiamos los campos depsues de agregar
        self.limpiar_campos()
    #funcion para limpiar los campos
    def limpiar_campos(self):
        #borramos el contenido de cada campo
        self.entrada_placa.delete(0, tk.END)
        self.entrada_marca.delete(0, tk.END)
        self.entrada_modelo.delete(0, tk.END)
        self.entrada_propietario.delete(0, tk.END)