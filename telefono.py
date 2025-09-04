from dispositivo import Dispositivo


class Telefono(Dispositivo):
    def __init__(self, marca, modelo, precio, camara):
        super().__init__(marca, modelo, precio)
        self.camara = camara

    def get_precio_telefono(self):
        return self.get_precio()
    
    def set_precio_telefono(self, nuevo_precio_telefono):
        if nuevo_precio_telefono <= 0:
            print("El precio no puede ser menor o igual a 0")
        else: 
            self.set_precio(nuevo_precio_telefono)
            print("precio actualizado - telefono")
    
    def descripcion(self):
        precio_telefono = self.get_precio_telefono()
        objeto_descripcion_telefono={
            "marca": self.marca,
            "modelo": self.modelo,
            "precio": precio_telefono,
            "camara": self.camara
        }
        return f"-Descripcion telefono | Marca: {objeto_descripcion_telefono['marca']} | Modelo: {objeto_descripcion_telefono['modelo']} | Precio: ${objeto_descripcion_telefono['precio']} clp | Camara: {objeto_descripcion_telefono['camara']} MP"