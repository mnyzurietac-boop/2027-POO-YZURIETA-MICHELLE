# Sistema básico de gestión de mascotas usando Programación Tradicional.
# En este enfoque se utilizan únicamente variables, estructuras de datos simples y funciones,
# sin emplear clases ni objetos.


def solicitar_edad() -> int:
    """Solicita la edad de la mascota por teclado y valida que sea un número entero no negativo."""
    while True:
        entrada = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(entrada)
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            return edad
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero para la edad.")


def solicitar_texto(mensaje: str) -> str:
    """Solicita un texto no vacío por teclado."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío. Intente nuevamente.")


def registrar_mascota() -> dict:
    """
    Solicita los datos básicos de la mascota mediante teclado
    y los almacena en un diccionario (sin usar clases ni objetos).
    """
    print("=== REGISTRO DE MASCOTA (PROGRAMACIÓN TRADICIONAL) ===")
    nombre = solicitar_texto("Ingrese el nombre de la mascota: ")
    especie = solicitar_texto("Ingrese la especie de la mascota (ej. Perro, Gato, Ave): ")
    edad = solicitar_edad()

    # Retornamos los datos agrupados en un diccionario simple
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_informacion(mascota: dict) -> None:
    """Muestra en consola de forma organizada la información registrada de la mascota."""
    print("\n=== INFORMACIÓN DE LA MASCOTA REGISTRADA ===")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} año(s)")
    print("=============================================")


def main() -> None:
    """Función principal que coordina el flujo secuencial del programa."""
    # Registro de la mascota mediante función y entrada por teclado
    mascota_registrada = registrar_mascota()

    # Visualización de los datos registrados
    mostrar_informacion(mascota_registrada)


if __name__ == "__main__":
    main()
