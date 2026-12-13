# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Michelle Nicole Yzurieta Candel  
**Asignatura:** Programación Orientada a Objetos  

## Objetivo
Comparar de forma práctica la **Programación Tradicional** y la **Programación Orientada a Objetos (POO)** en Python mediante la resolución de un mismo problema: el registro y visualización de la información básica de una mascota (`nombre`, `especie` y `edad`).

## Estructura de la carpeta `semana 3`

```text
semana 3/
├── programacion_tradicional/
│   ├── README.md
│   └── tradicional.py
├── programacion_poo/
│   ├── README.md
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Descripción de los programas desarrollados

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)
Resuelve el problema utilizando únicamente **variables, diccionarios y funciones**, sin emplear clases ni objetos. El flujo es secuencial: solicita los datos de la mascota por teclado mediante funciones de validación (`solicitar_texto`, `solicitar_edad`, `registrar_mascota`) y posteriormente imprime la ficha organizada con `mostrar_informacion`.

### 2. Programación Orientada a Objetos (`programacion_poo/`)
Resuelve el mismo problema aplicando abstracción, encapsulación y modularización en dos archivos:
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: importa la clase `Mascota`, crea múltiples objetos (`mascota_1`, `mascota_2`, `mascota_3`) y ejecuta sus métodos.

## Cómo ejecutar los programas

### Programa Tradicional
```bash
cd "parcial 1/semana 3/programacion_tradicional"
python tradicional.py
```

### Programa Orientado a Objetos
```bash
cd "parcial 1/semana 3/programacion_poo"
python main.py
```

## Reflexión sobre las diferencias encontradas

Al desarrollar la misma solución con ambos paradigmas se observan diferencias claras en la organización del código y el manejo de la información:

| Aspecto | Programación Tradicional | Programación Orientada a Objetos (POO) |
| :--- | :--- | :--- |
| **Unidad principal** | Funciones independientes que procesan datos externos. | Clases y objetos que unen datos (atributos) y comportamiento (métodos). |
| **Gestión de datos** | Los datos viajan como variables o diccionarios entre funciones. | Cada objeto mantiene su propio estado interno de forma encapsulada. |
| **Organización del código** | Flujo secuencial en un solo módulo centrado en las acciones (*qué hace*). | Modularización por entidades del mundo real (*qué es y qué puede hacer*). |
| **Reutilización y escalabilidad** | Si el sistema crece (varias mascotas, nuevos comportamientos), se requieren más funciones y estructuras separadas. | Basta con instanciar nuevos objetos `Mascota` o ampliar la clase sin alterar el resto del programa. |

En conclusión, la **Programación Tradicional** resulta directa y práctica para scripts pequeños y flujos lineales, mientras que la **Programación Orientada a Objetos** ofrece una estructura más limpia, modular y fácil de mantener cuando se modelan entidades con datos y comportamientos propios que deben escalar.
