# Archivo principal del programa en Programación Orientada a Objetos.
# Se encarga de importar la clase Mascota, instanciar objetos y ejecutar sus métodos.

from mascota import Mascota


def main() -> None:
    """Crea objetos de la clase Mascota y ejecuta sus métodos."""
    print("=== GESTIÓN DE MASCOTAS (PROGRAMACIÓN ORIENTADA A OBJETOS) ===\n")

    # Creación (instanciación) de objetos de la clase Mascota
    mascota_1 = Mascota("Rocky", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)
    mascota_3 = Mascota("Piolín", "Ave", 1)

    # Agrupamos los objetos para recorrerlos de manera uniforme
    mascotas = [mascota_1, mascota_2, mascota_3]

    # Ejecución de los métodos definidos en cada objeto
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()


if __name__ == "__main__":
    main()
