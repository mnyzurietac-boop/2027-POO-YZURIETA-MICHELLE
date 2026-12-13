# Programación Tradicional — Registro de Mascotas

## Descripción
Esta carpeta contiene la solución del problema de gestión básica de mascotas aplicando el paradigma de **Programación Tradicional (estructurada/procedimental)** en Python.

El programa se enfoca en descomponer la tarea en **funciones independientes** y **variables** que almacenan temporalmente los datos ingresados por teclado, sin utilizar clases ni objetos.

## Archivo incluido
- `tradicional.py`: Implementa el registro de una mascota (nombre, especie y edad) por teclado y muestra sus datos organizados en consola.

## Estructura y funciones principales
- `solicitar_texto(mensaje)`: valida que los campos de texto (`nombre` y `especie`) no estén vacíos.
- `solicitar_edad()`: valida que la `edad` ingresada sea un número entero mayor o igual a cero.
- `registrar_mascota()`: recopila los datos de la mascota mediante `input()` y los devuelve en un diccionario.
- `mostrar_informacion(mascota)`: imprime en pantalla la ficha con los datos registrados.
- `main()`: coordina el flujo secuencial del programa.

## Ejecución
Desde esta carpeta, ejecutar en la terminal:

```bash
python tradicional.py
```

### Ejemplo de ejecución
```text
=== REGISTRO DE MASCOTA (PROGRAMACIÓN TRADICIONAL) ===
Ingrese el nombre de la mascota: Max
Ingrese la especie de la mascota (ej. Perro, Gato, Ave): Perro
Ingrese la edad de la mascota (en años): 3

=== INFORMACIÓN DE LA MASCOTA REGISTRADA ===
Nombre  : Max
Especie : Perro
Edad    : 3 año(s)
=============================================
```
