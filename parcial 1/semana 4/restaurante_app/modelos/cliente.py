# Modelo que representa a un cliente del restaurante y su pedido actual.

from modelos.producto import Producto


class Cliente:
    """Representa a una persona que visita el restaurante y realiza un pedido."""

    def __init__(self, cedula: str, nombre: str, mesa: int, telefono: str) -> None:
        """Inicializa los datos del cliente y su lista vacía de productos pedidos."""
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.telefono = telefono
        self.pedido = []

    def agregar_a_pedido(self, producto: Producto) -> bool:
        """Agrega un producto al pedido del cliente si se encuentra disponible."""
        if not producto.disponible:
            print(
                f"No se pudo agregar '{producto.nombre}' al pedido de {self.nombre}: "
                "el producto está agotado."
            )
            return False

        self.pedido.append(producto)
        print(f"Producto '{producto.nombre}' agregado al pedido de {self.nombre}.")
        return True

    def calcular_total(self) -> float:
        """Calcula el valor total a pagar por los productos del pedido."""
        total = 0.0
        for producto in self.pedido:
            total += producto.precio
        return total

    def mostrar_pedido(self) -> None:
        """Imprime en consola el detalle del pedido del cliente y el total a pagar."""
        print(f"\n--- Pedido de {self.nombre} (Mesa {self.mesa}) ---")
        if not self.pedido:
            print("Aún no tiene productos registrados en su pedido.")
            return

        for producto in self.pedido:
            print(f"  * {producto.nombre} - ${producto.precio:.2f}")
        print(f"Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self) -> str:
        """Devuelve una representación en texto con los datos del cliente."""
        return (
            f"Cliente: {self.nombre} | Cédula: {self.cedula} | "
            f"Mesa: {self.mesa} | Teléfono: {self.telefono} | "
            f"Productos pedidos: {len(self.pedido)}"
        )
