# Modelo que representa un producto (plato, bebida o postre) del restaurante.


class Producto:
    """Representa un producto disponible en el menú del restaurante."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool = True,
    ) -> None:
        """Inicializa los atributos básicos de un producto del menú."""
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza el estado de disponibilidad del producto."""
        self.disponible = disponible

    def __str__(self) -> str:
        """Devuelve una representación legible en texto del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return (
            f"[{self.codigo}] {self.nombre} ({self.categoria}) - "
            f"${self.precio:.2f} [{estado}]"
        )
