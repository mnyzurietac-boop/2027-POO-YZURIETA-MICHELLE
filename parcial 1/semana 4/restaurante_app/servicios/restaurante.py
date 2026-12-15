# Servicio encargado de gestionar los productos del menú y los clientes del restaurante.

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el menú de productos, los clientes registrados y la toma de pedidos."""

    def __init__(self, nombre: str, direccion: str) -> None:
        """Inicializa el restaurante con su nombre, dirección, menú y lista de clientes."""
        self.nombre = nombre
        self.direccion = direccion
        self.menu = []
        self.clientes = []

    def agregar_producto(self, producto: Producto) -> None:
        """Registra un nuevo producto en el menú del restaurante."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente dentro del sistema del restaurante."""
        self.clientes.append(cliente)

    def buscar_producto(self, codigo: str):
        """Busca un producto en el menú por su código; devuelve None si no existe."""
        for producto in self.menu:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_cliente(self, cedula: str):
        """Busca un cliente registrado por su cédula; devuelve None si no existe."""
        for cliente in self.clientes:
            if cliente.cedula == cedula:
                return cliente
        return None

    def tomar_pedido(self, cedula_cliente: str, codigo_producto: str) -> None:
        """Asocia un producto del menú al pedido de un cliente registrado."""
        cliente = self.buscar_cliente(cedula_cliente)
        if cliente is None:
            print(f"No se encontró un cliente con cédula {cedula_cliente}.")
            return

        producto = self.buscar_producto(codigo_producto)
        if producto is None:
            print(f"No se encontró un producto con código {codigo_producto}.")
            return

        cliente.agregar_a_pedido(producto)

    def mostrar_menu(self) -> None:
        """Muestra todos los productos registrados en el menú."""
        print(f"\n=== MENÚ DE {self.nombre.upper()} ===")
        if not self.menu:
            print("No hay productos registrados en el menú.")
            return

        for producto in self.menu:
            print(producto)

    def mostrar_clientes(self) -> None:
        """Muestra la lista de clientes registrados en el restaurante."""
        print(f"\n=== CLIENTES REGISTRADOS EN {self.nombre.upper()} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(cliente)

    def __str__(self) -> str:
        """Devuelve un resumen general del estado del restaurante."""
        return (
            f"Restaurante: {self.nombre} | Dirección: {self.direccion} | "
            f"Productos en menú: {len(self.menu)} | Clientes registrados: {len(self.clientes)}"
        )
