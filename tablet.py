from dispositivo import Dispositivo

class Tablet(Dispositivo):
    def __init__(self, marca, modelo, precio, pulgadas):
        super().__init__(marca, modelo, precio)
        self.pulgadas = pulgadas

    def get_precio_tablet(self):
        return self.get_precio()
    
    def set_precio_tablet(self, nuevo_precio_tablet):
        if nuevo_precio_tablet <= 0:
            print("El precio no puede ser menor o igual a 0")
        else: 
            self.set_precio(nuevo_precio_tablet)
            print("Se actualizo el precio de tablet")

    def descripcion(self):
        precio_tablet= self.get_precio_tablet()
        objeto_descripcion_tablet= {
            "marca": self.marca,
            "modelo": self.modelo,
            "precio": precio_tablet,
            "pulgadas": self.pulgadas
        }
        return f"-Descripción de tablet | Marca: {objeto_descripcion_tablet['marca']} | Modelo: {objeto_descripcion_tablet['modelo']} | Precio: ${objeto_descripcion_tablet['precio']} | Pulgadas {objeto_descripcion_tablet['pulgadas']} tamaño de pantalla"