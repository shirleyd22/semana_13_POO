#esta clase representa un vehiculo dentro del sistema

class Vehiculo:
    #el constructor se ejecuta cuando se crea un nuevo vehiculo
    def __init__(self, placa, marca, modelo, propietario):
        #guardamos la infromacion del vehiculo
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.propietario = propietario
    #metodo para mostrar el vehiculo como texto
    def __str__(self):
        return f"{self.placa} {self.marca} {self.modelo} {self.propietario}"
