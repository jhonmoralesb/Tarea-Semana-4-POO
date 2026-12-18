# Clase que representa un producto del restaurante
class Producto:

    # Constructor de la clase
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Método para mostrar la información del producto
    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Categoría: {self.categoria}"