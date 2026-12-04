class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_informacion(self):
        print(f"Producto: {self.nombre} | Precio: ${self.precio} | Stock: {self.stock}")

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Se vendieron {cantidad} unidades de {self.nombre}. Stock restante: {self.stock}")
        else:
            print(f"No hay suficiente stock de {self.nombre}.")


producto1 = Producto("Teclado", 45.00, 10)
producto2 = Producto("Mouse", 25.50, 8)

producto1.mostrar_informacion()
producto2.mostrar_informacion()

producto1.vender(3)
producto2.vender(2)

producto1.mostrar_informacion()
producto2.mostrar_informacion()