# Programación Orientada a Objetos (POO) — Registro de Mascotas

## Descripción
Esta carpeta contiene la solución equivalente del sistema de gestión de mascotas aplicando el paradigma de **Programación Orientada a Objetos (POO)** en Python.

El proyecto se encuentra modularizado en dos archivos para separar la definición del modelo (`mascota.py`) de la lógica de ejecución (`main.py`).

## Archivos incluidos
- `mascota.py`: Define la clase `Mascota` con sus atributos y métodos.
- `main.py`: Importa la clase `Mascota`, crea instancias (objetos) y ejecuta sus métodos.

## Conceptos de POO aplicados
- **Clase (`Mascota`)**: Plantilla que representa el concepto de una mascota.
- **Abstracción**: Se seleccionan únicamente los datos y comportamientos relevantes del mundo real (`nombre`, `especie`, `edad`, `mostrar_informacion()`, `hacer_sonido()`).
- **Atributos**:
  - `nombre`: Nombre de la mascota.
  - `especie`: Tipo de animal (Perro, Gato, Ave, etc.).
  - `edad`: Edad en años.
- **Métodos**:
  - `mostrar_informacion()`: Muestra en consola los datos de la instancia actual.
  - `hacer_sonido()`: Imprime el sonido característico según la especie de la mascota.
- **Objetos (instancias)**: En `main.py` se crean múltiples objetos independientes (`mascota_1`, `mascota_2`, `mascota_3`), cada uno con su propio estado.

## Ejecución
Desde esta carpeta, ejecutar en la terminal:

```bash
python main.py
```

### Ejemplo de ejecución
```text
=== GESTIÓN DE MASCOTAS (PROGRAMACIÓN ORIENTADA A OBJETOS) ===

--- INFORMACIÓN DE LA MASCOTA ---
Nombre  : Rocky
Especie : Perro
Edad    : 4 año(s)
Rocky (Perro) dice: ¡Guau, guau!

--- INFORMACIÓN DE LA MASCOTA ---
Nombre  : Luna
Especie : Gato
Edad    : 2 año(s)
Luna (Gato) dice: ¡Miau, miau!

--- INFORMACIÓN DE LA MASCOTA ---
Nombre  : Piolín
Especie : Ave
Edad    : 1 año(s)
Piolín (Ave) dice: ¡Pío, pío!
```
