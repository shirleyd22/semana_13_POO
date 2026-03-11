#importamos la clase vehiulo
from modelos.vehiculo import Vehiculo
#esta clase maneja las operaciones del garaje

class GarajeServicio:
    def __init__(self):
        #lista donde se guardaran los vehiculos registrados
        self.vehiculo = []
    #metodo para gregar un vehiculo a la lista
    def agregar_vehiculo(self, vehiculo):
        self.vehiculo.append(vehiculo)
    #metodo para obtener la lista de vehiculos registrados
    def obtener_vehiculo(self):
        return self.vehiculo
