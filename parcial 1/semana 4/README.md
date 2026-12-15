# Tarea Semana 4: Organización modular de un proyecto Python aplicando Programación Orientada a Objetos

**Estudiante:** Michelle Nicole Yzurieta Candel  
**Asignatura:** Programación Orientada a Objetos  

## Descripción del sistema desarrollado
Se desarrolló un sistema básico de gestión de restaurante en Python aplicando los principios de la Programación Orientada a Objetos (POO) y una arquitectura modular. El sistema permite administrar los productos disponibles en el menú (`Producto`), registrar a los comensales y sus consumos (`Cliente`), y coordinar la toma de pedidos y consultas generales desde un servicio central (`Restaurante`).

Cada clase cuenta con su constructor `__init__()`, atributos propios del dominio, métodos de gestión y el método especial `__str__()` para representar los objetos como texto legible en consola.

## Estructura del proyecto

```text
semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada módulo
- `modelos/producto.py`: Define la clase `Producto` (código, nombre, categoría, precio y disponibilidad) y permite actualizar su disponibilidad o mostrar su información formateada.
- `modelos/cliente.py`: Define la clase `Cliente` (cédula, nombre, mesa, teléfono y lista de pedido), gestionando la adición de productos disponibles, el cálculo del total y el detalle del pedido.
- `servicios/restaurante.py`: Define la clase `Restaurante`, encargada de administrar la lista de productos del menú, el registro de clientes, las búsquedas y la coordinación de pedidos importando los modelos `Producto` y `Cliente`.
- `main.py`: Punto de arranque del programa. Importa las clases de `modelos` y `servicios`, instancia los objetos y ejecuta los métodos que demuestran el funcionamiento integral del sistema.

## Ejecución del programa
Desde la carpeta `restaurante_app/`, ejecutar:

```bash
cd "parcial 1/semana 4/restaurante_app"
python main.py
```

## Reflexión sobre la modularización y separación de responsabilidades
Separar un proyecto en módulos (`modelos`, `servicios` y `main.py`) permite que cada archivo tenga una responsabilidad única y clara. De este modo, las entidades del negocio (`Producto` y `Cliente`) no dependen de la lógica de coordinación general, y el servicio (`Restaurante`) centraliza las operaciones sin mezclarse con la inicialización del programa. Esta organización facilita leer el código, detectar errores rápidamente, reutilizar clases en otros módulos y escalar el sistema en futuras entregas sin reescribir todo desde cero.
