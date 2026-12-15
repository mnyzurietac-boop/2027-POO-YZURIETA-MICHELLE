# Punto de entrada principal del sistema de gestión de restaurante.
# Aquí se instancian los modelos y el servicio para demostrar el flujo del sistema.

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    """Coordina la creación de objetos y la ejecución de operaciones del restaurante."""
    # 1. Crear el servicio principal del restaurante
    restaurante = Restaurante("Sabores del Ecuador", "Av. Amazonas N34-120")
    print("=== INICIO DEL SISTEMA ===")
    print(restaurante)

    # 2. Crear productos del menú (platos, bebidas y postres)
    producto_1 = Producto("P001", "Encebollado Mixto", "Plato fuerte", 5.50)
    producto_2 = Producto("P002", "Seco de Pollo", "Plato fuerte", 6.25)
    producto_3 = Producto("B001", "Jugo de Naranjilla", "Bebida", 1.75)
    producto_4 = Producto("D001", "Tres Leches", "Postre", 3.00)

    # Marcamos un producto como agotado para probar el control de disponibilidad
    producto_4.cambiar_disponibilidad(False)

    # 3. Agregar los productos al menú del restaurante
    restaurante.agregar_producto(producto_1)
    restaurante.agregar_producto(producto_2)
    restaurante.agregar_producto(producto_3)
    restaurante.agregar_producto(producto_4)

    # Mostrar el menú registrado usando __str__() de cada Producto
    restaurante.mostrar_menu()

    # 4. Crear clientes y registrarlos en el restaurante
    cliente_1 = Cliente("0912345678", "Michelle Yzurieta", 4, "0991234567")
    cliente_2 = Cliente("0987654321", "Carlos Mendoza", 7, "0987654321")

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # 5. Gestionar pedidos a través del servicio Restaurante
    print("\n=== REGISTRO DE PEDIDOS ===")
    restaurante.tomar_pedido("0912345678", "P001")
    restaurante.tomar_pedido("0912345678", "B001")
    restaurante.tomar_pedido("0912345678", "D001")  # Producto agotado
    restaurante.tomar_pedido("0987654321", "P002")
    restaurante.tomar_pedido("0987654321", "B001")

    # 6. Mostrar resumen de clientes registrados y detalle de cada pedido
    restaurante.mostrar_clientes()
    cliente_1.mostrar_pedido()
    cliente_2.mostrar_pedido()

    # 7. Mostrar estado final del restaurante usando __str__()
    print("\n=== ESTADO FINAL DEL RESTAURANTE ===")
    print(restaurante)


if __name__ == "__main__":
    main()
