
from dispositivo import Dispositivo

class Computadora(Dispositivo):
    def __init__ (self, marca, modelo, precio, ram):
        super().__init__(marca, modelo, precio)
        self.ram = ram

        
    def get_precio_computadora(self):
            return self.get_precio()
        
    def set_precio_computadora(self, nuevo_precio_computadora):
            if nuevo_precio_computadora <= 0:
                print("El precio no puede ser menor o igual a 0")
            else: 
                self.set_precio(nuevo_precio_computadora)
                print("precio actualizado - computadora")

    def descripcion(self):
            precio_computadora = self.get_precio_computadora()
            computadora_ram = self.ram
            objeto_descripcion_computadora = {
                "marca": self.marca,
                "modelo": self.modelo,
                "precio": precio_computadora,
                "ram": computadora_ram
            }
            return f"-Descripcion computadora | Marca: {objeto_descripcion_computadora['marca']} | Modelo: {objeto_descripcion_computadora['modelo']} | Precio: ${objeto_descripcion_computadora['precio']} clp | RAM: {objeto_descripcion_computadora['ram']} GB "
