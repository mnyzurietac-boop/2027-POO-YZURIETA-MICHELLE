# Definición de la clase Mascota aplicando Programación Orientada a Objetos.
# Se modela una mascota mediante abstracción: sus características esenciales (atributos)
# y su comportamiento (métodos) quedan encapsulados en una sola entidad.

SONIDOS_POR_ESPECIE = {
    "perro": "¡Guau, guau!",
    "gato": "¡Miau, miau!",
    "ave": "¡Pío, pío!",
    "pájaro": "¡Pío, pío!",
    "vaca": "¡Muuu!",
    "conejo": "(hace un suave sonido con su nariz)",
}


class Mascota:
    """Representa una mascota del mundo real con sus datos básicos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """
        Constructor de la clase Mascota.
        Inicializa los atributos esenciales del objeto.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola la información organizada de la mascota."""
        print("--- INFORMACIÓN DE LA MASCOTA ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")

    def hacer_sonido(self) -> None:
        """Emite el sonido característico de la mascota según su especie."""
        especie_normalizada = self.especie.strip().lower()
        sonido = SONIDOS_POR_ESPECIE.get(
            especie_normalizada,
            f"(sonido característico de {self.especie})",
        )
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
