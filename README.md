# Sistema de Gestión de Restaurante — restaurante_app_v2

## Descripción

Este proyecto es una aplicación de consola desarrollada en **Python 3** que permite gestionar productos, bebidas y clientes de un restaurante. Se implementa utilizando **Programación Orientada a Objetos (POO)** con énfasis en **herencia, polimorfismo y principios SOLID**.

## Estructura del proyecto

```
restaurante_app_v2/
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase base Producto
│   ├── bebida.py        # Clase Bebida (hereda de Producto)
│   └── cliente.py       # Clase Cliente (@dataclass)
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Clase de servicio que administra colecciones
├── main.py              # Menú interactivo y punto de arranque
└── README.md            # Este archivo
```

## Entidades

### Producto (`modelos/producto.py`)
- Clase base que representa un producto general del restaurante.
- Atributos: `codigo`, `nombre`, `categoria`, `precio`.
- Implementa `@property` y `@setter` para controlar el acceso y validar datos.
- Método `mostrar_informacion()` que las clases hijas pueden sobrescribir.

### Bebida (`modelos/bebida.py`)
- Clase hija de `Producto` que amplía el sistema sin modificar el código existente.
- Atributos adicionales: `tamaño`, `tipo_envase`.
- Sobrescribe `mostrar_informacion()` para incluir sus datos específicos.
- Demuestra el principio **O (Abierto/Cerrado)** y **L (Sustitución de Liskov)**.

### Cliente (`modelos/cliente.py`)
- Clase implementada con `@dataclass` para reducir código repetitivo.
- Atributos: `identificacion`, `nombre`, `correo`.
- Validaciones adicionales en `__post_init__`.

### Restaurante (`servicios/restaurante.py`)
- Clase de servicio que administra una única lista de productos y una lista de clientes.
- Los objetos `Bebida` se almacenan junto con los objetos `Producto` en la misma colección.
- Al listar, invoca `mostrar_informacion()` de forma polimórfica sin verificar el tipo concreto.
- Valida que no se repitan códigos de productos ni identificaciones de clientes.

## Principios SOLID aplicados

| Principio | Aplicación en el proyecto |
|-----------|---------------------------|
| **S — Responsabilidad Única** | Cada clase tiene una sola responsabilidad. `Producto` y `Bebida` representan productos, `Cliente` representa clientes, `Restaurante` administra colecciones, y `main.py` coordina la interacción por consola. |
| **O — Abierto/Cerrado** | La clase `Bebida` amplía el sistema mediante herencia sin reescribir la lógica general del servicio. |
| **L — Sustitución de Liskov** | Un objeto `Bebida` puede utilizarse como un `Producto` sin generar errores ni alterar el comportamiento esperado. El servicio la trata indistintamente. |

## Menú interactivo

```
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------
6. Salir
```

## Cómo ejecutar

1. Asegúrese de tener **Python 3.10+** instalado.
2. Abra una terminal en la carpeta del proyecto.
3. Ejecute:

```bash
python main.py
```

4. Siga las instrucciones del menú interactivo para registrar productos, bebidas y clientes.

## Flujo de datos

```
Usuario ingresa datos por consola (input)
           ↓
main.py crea el objeto (Producto, Bebida o Cliente)
           ↓
Restaurante recibe el objeto y lo almacena en la colección
           ↓
Al listar, se invoca mostrar_informacion() de forma polimórfica
           ↓
El usuario ve el resultado en consola
```

## Requisitos cumplidos

- [x] Estructura modular con carpetas `modelos/` y `servicios/`.
- [x] Clase `Producto` con constructor tradicional y `@property` / `@setter`.
- [x] Clase `Bebida` que hereda de `Producto` y añade atributos propios.
- [x] Clase `Cliente` implementada con `@dataclass`.
- [x] Clase `Restaurante` que administra productos y clientes en colecciones.
- [x] Polimorfismo en el listado de productos (sin `isinstance`).
- [x] Validación de códigos de productos únicos.
- [x] Validación de identificaciones de clientes únicas.
- [x] Menú interactivo en `main.py` sin objetos quemados en el código.
- [x] Anotaciones de tipo en constructores, métodos y funciones.
- [x] Identificadores descriptivos y convenciones de nombres en Python.
- [x] Archivo `README.md` con documentación del proyecto.
