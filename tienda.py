
from dispositivo import Dispositivo

class Tienda:
    def __init__(self):
        self.catalogo = []

    def agregar_dispostivo(self, dispositivo):
        dispositivo_nuevo = dispositivo
        add_catalogo = self.catalogo
        add_catalogo.append(dispositivo_nuevo)
        print("Se añade:", dispositivo.descripcion())

    def modificar_precio_dispositivo(self, dispositivo_a_modificar, nuevo_precio):
        catalogo = self.catalogo
        for dispositivo in catalogo:
            if dispositivo is dispositivo_a_modificar:
                print(f"Modificando precio del dispositivo: dispositivo {dispositivo.descripcion()}")
                print(f"Precio anterior: ${dispositivo.get_precio()}")
                dispositivo.set_precio(nuevo_precio)
                print(f"Nuevo precio: ${dispositivo.get_precio()}")
                return
            # else:
            #     print("El dispositivo no se encuentra en el catálogo")


    def mostrar_catalogo(self):
        catalogo= self.catalogo
        print("--- ************ ---")
        print("Total de Dispositivo en el Almacen: ", len(catalogo))
        print("-------------***---------------")
        print("Catalogo del Almacen")
        print("-------------***---------------")
        total = 0
        for index, dispositivo in enumerate(catalogo):
            print(f"({index + 1} | {dispositivo.descripcion()} |  Precio lista: ${dispositivo.get_precio()})")
            total += dispositivo.get_precio()
        print(f"Total del valor de los dispositivo almacenados: ${total}")