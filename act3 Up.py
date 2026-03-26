# Clase base (padre)
class Servicio:
    def __init__(self, nombre):
        self.nombre = nombre  # atributo que se hereda

    def mostrar(self):
        print("Cliente:", self.nombre)


# Clase hija que hereda de Servicio
class Unas(Servicio):
    def precio(self):
        return 200


# Otra clase hija
class Manicura(Servicio):
    def precio(self):
        return 150


# Programa principal
c1 = Unas("Maru")   # objeto de la clase Unas
c2 = Manicura("Ana")  # objeto de la clase Manicura

#prueba de programa
c1.mostrar()
print("Precio:", c1.precio())

c2.mostrar()
print("Precio:", c2.precio())
