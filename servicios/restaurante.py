# Importamos las clases de los modelos
from modelos.producto import Producto
from modelos.cliente import Cliente


# Clase que administra el restaurante
class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Método para registrar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Método para registrar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Método para mostrar los productos registrados
    def mostrar_productos(self):
        print("\nPRODUCTOS DEL RESTAURANTE")
        for producto in self.productos:
            print(producto)

    # Método para mostrar los clientes registrados
    def mostrar_clientes(self):
        print("\nCLIENTES DEL RESTAURANTE")
        for cliente in self.clientes:
            print(cliente)