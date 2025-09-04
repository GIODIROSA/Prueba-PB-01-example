
# modelo de importación
from dispositivo import Dispositivo
from computadora import Computadora
from telefono import Telefono
from tablet import Tablet
from tienda import Tienda

tienda = Tienda()

def main():

    # Carga de argumento de los dispositivos
    telefono_samsung = Dispositivo("Samsung", "A50", 250000)
    computadora = Computadora("Asus", "ROG", 120000000, 32)
    telefono_iphone = Telefono("Apple", "Iphone 14", 800000, 12)
    tablet = Tablet("Samsung", "Galaxy tab 9", 300000, 10)
    telefono_honor = Telefono("Honor", "honor xdc", 800000, 12)
    
   

    #Descripciones generales de los dispositivos - polimorfimos
    telefono_samsung.descripcion()
    computadora.descripcion()
    telefono_iphone.descripcion()
    tablet.descripcion()


    #Cargar dispositivos
    tienda.agregar_dispostivo(telefono_samsung)
    tienda.agregar_dispostivo(telefono_iphone)
    tienda.agregar_dispostivo(computadora)
    tienda.agregar_dispostivo(tablet)
    tienda.agregar_dispostivo(telefono_honor)

    #Mostrar catalogo sin el precio modificado
    tienda.mostrar_catalogo()

    #Modificar un precio de un dispositivo
    tienda.modificar_precio_dispositivo(telefono_honor, 1300000)
    tienda.modificar_precio_dispositivo(computadora, 1300000)

     #Mostrar catalogo con precio modificado
    tienda.mostrar_catalogo()
    


if __name__ == "__main__":
    main()
    print("end of program")





