# Importamos las clases necesarias
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos el objeto restaurante
mi_restaurante = Restaurante("Restaurante Amazónico")

# Creamos los productos
producto1 = Producto("Maito de pescado", 8.00, "Plato típico")
producto2 = Producto("Chicha de yuca", 2.50, "Bebida")

# Creamos los clientes
cliente1 = Cliente("Juan Pérez", "2100000001")
cliente2 = Cliente("María López", "2100000002")

# Registramos los productos
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)

# Registramos los clientes
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostramos la información
print("================================")
print(" BIENVENIDOS AL RESTAURANTE")
print(mi_restaurante.nombre)
print("================================")

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()