
class Dispositivo:
    def __init__(self, marca, modelo, precio):
        self.marca= marca
        self.modelo = modelo
        self.__precio = precio

    def conectarClass(self):
        return print("dispotivo conectado")
    
    def get_precio(self):
            return self.__precio
    
    def set_precio(self, precio_nuevo):
        if precio_nuevo <= 0:
            print("El precio debe ser mayor a 0")
        else:
            self.__precio = precio_nuevo
            print("precio actualizado")
    
    def descripcion(self):
        precio = self.get_precio()
        objeto_descripcion = {
            "marca": self.marca,
            "modelo": self.modelo,
            "precio": precio,
        }
        return f"-Descripcion computadora | Marca: {objeto_descripcion['marca']} | Modelo: {objeto_descripcion['modelo']} | Precio: ${objeto_descripcion['precio']} clp "
            





        
