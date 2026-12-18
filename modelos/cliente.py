# Clase que representa a un cliente del restaurante
class Cliente:

    # Constructor de la clase
    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

    # Método para mostrar la información del cliente
    def __str__(self):
        return f"Cliente: {self.nombre} | Identificación: {self.identificacion}"