"""
Módulo: main.py
Punto de arranque del sistema de restaurante (versión mejorada).
Responsabilidad exclusiva: mostrar el menú, solicitar datos al usuario,
crear objetos y delegar las operaciones al servicio Restaurante.

NO administra directamente las listas internas; esa responsabilidad
pertenece a la clase Restaurante en servicios/restaurante.py.
"""

from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    """Dibuja el menú principal en consola."""
    print()
    print("=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("-" * 40)
    print("4. Listar productos")
    print("5. Listar clientes")
    print("-" * 40)
    print("6. Salir")
    print("=" * 40)


def solicitar_opcion() -> str:
    """Solicita y retorna la opción elegida por el usuario."""
    return input("Seleccione una opción: ").strip()


def _solicitar_texto_no_vacio(mensaje: str) -> str:
    """Solicita un texto al usuario hasta que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("[Error] Este campo no puede estar vacío.")


def _solicitar_precio() -> float:
    """Solicita un precio válido mayor que cero."""
    while True:
        try:
            valor = float(input("Precio ($): ").strip())
            if valor > 0:
                return valor
            print("[Error] El precio debe ser mayor que cero.")
        except ValueError:
            print("[Error] Ingrese un valor numérico válido.")


# ------------------------------------------------------------------
# Opción 1: Registrar producto
# ------------------------------------------------------------------

def registrar_producto(restaurante: Restaurante) -> None:
    """
    Flujo: input() → constructor Producto → registrar_producto() en Restaurante.
    """
    print("\n--- REGISTRO DE PRODUCTO ---")

    codigo = _solicitar_texto_no_vacio("Código del producto: ")
    if restaurante.existe_producto(codigo):
        print(f"[Error] Ya existe un producto con el código '{codigo}'.")
        return

    nombre = _solicitar_texto_no_vacio("Nombre del producto: ")
    categoria = _solicitar_texto_no_vacio("Categoría (ej: Platos fuertes, Entradas): ")
    precio = _solicitar_precio()

    # Crear objeto Producto mediante constructor tradicional __init__
    producto = Producto(codigo=codigo, nombre=nombre, categoria=categoria, precio=precio)

    # Delegar el registro al servicio
    restaurante.registrar_producto(producto)
    print(f"\n[Éxito] Producto '{producto.nombre}' (código: {producto.codigo}) registrado.")


# ------------------------------------------------------------------
# Opción 2: Registrar bebida
# ------------------------------------------------------------------

def registrar_bebida(restaurante: Restaurante) -> None:
    """
    Flujo: input() → constructor Bebida → registrar_producto() en Restaurante.
    Bebida se almacena en la misma lista de productos que Producto (polimorfismo).
    """
    print("\n--- REGISTRO DE BEBIDA ---")

    codigo = _solicitar_texto_no_vacio("Código de la bebida: ")
    if restaurante.existe_producto(codigo):
        print(f"[Error] Ya existe un producto con el código '{codigo}'.")
        return

    nombre = _solicitar_texto_no_vacio("Nombre de la bebida: ")
    categoria = _solicitar_texto_no_vacio("Categoría (ej: Bebidas frías, Jugos): ")
    precio = _solicitar_precio()
    tamaño = _solicitar_texto_no_vacio("Tamaño (ej: 500 ml, 1 L, Mediano): ")
    tipo_envase = _solicitar_texto_no_vacio("Tipo de envase (ej: Botella, Lata, Vaso): ")

    # Crear objeto Bebida mediante constructor que reutiliza el de Producto
    bebida = Bebida(
        codigo=codigo,
        nombre=nombre,
        categoria=categoria,
        precio=precio,
        tamaño=tamaño,
        tipo_envase=tipo_envase
    )

    # Delegar el registro al servicio (mismo método que para Producto)
    restaurante.registrar_producto(bebida)
    print(f"\n[Éxito] Bebida '{bebida.nombre}' (código: {bebida.codigo}) registrada.")


# ------------------------------------------------------------------
# Opción 3: Registrar cliente
# ------------------------------------------------------------------

def registrar_cliente(restaurante: Restaurante) -> None:
    """
    Flujo: input() → constructor Cliente (@dataclass) → registrar_cliente() en Restaurante.
    """
    print("\n--- REGISTRO DE CLIENTE ---")

    identificacion = _solicitar_texto_no_vacio("Identificación (ej: cédula, pasaporte): ")
    if restaurante.existe_cliente(identificacion):
        print(f"[Error] Ya existe un cliente con la identificación '{identificacion}'.")
        return

    nombre = _solicitar_texto_no_vacio("Nombre del cliente: ")
    correo = input("Correo electrónico (opcional): ").strip()

    # Crear objeto Cliente mediante constructor generado por @dataclass
    cliente = Cliente(identificacion=identificacion, nombre=nombre, correo=correo)

    # Delegar el registro al servicio
    restaurante.registrar_cliente(cliente)
    print(f"\n[Éxito] Cliente '{cliente.nombre}' (ID: {cliente.identificacion}) registrado.")


# ------------------------------------------------------------------
# Opción 4: Listar productos
# ------------------------------------------------------------------

def listar_productos(restaurante: Restaurante) -> None:
    """
    Muestra todos los productos usando polimorfismo:
    invoca mostrar_informacion() sin verificar el tipo concreto.
    """
    print("\n--- LISTADO DE PRODUCTOS ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return

    print(f"Total de productos: {restaurante.cantidad_productos}\n")
    for indice, producto in enumerate(productos, start=1):
        print(f"[{indice}]")
        # Polimorfismo: Producto y Bebida responden al mismo mensaje
        print(producto.mostrar_informacion())
        print()


# ------------------------------------------------------------------
# Opción 5: Listar clientes
# ------------------------------------------------------------------

def listar_clientes(restaurante: Restaurante) -> None:
    """Muestra todos los clientes registrados."""
    print("\n--- LISTADO DE CLIENTES ---")
    clientes = restaurante.listar_clientes()
    if not clientes:
        print("No hay clientes registrados.")
        return

    print(f"Total de clientes: {restaurante.cantidad_clientes}\n")
    for indice, cliente in enumerate(clientes, start=1):
        print(f"[{indice}]")
        print(cliente.mostrar_informacion())
        print()


# ------------------------------------------------------------------
# Función principal
# ------------------------------------------------------------------

def main() -> None:
    """
    Bucle principal del menú interactivo.
    Mantiene el sistema en ejecución hasta que el usuario selecciona salir.
    """
    restaurante = Restaurante()

    print("Bienvenido al Sistema de Gestión de Restaurante")
    print("Los objetos se crean a partir de los datos que usted ingrese.")

    while True:
        mostrar_menu()
        opcion = solicitar_opcion()

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("\nGracias por usar el Sistema de Restaurante. ¡Hasta pronto!")
            break
        else:
            print("\n[Error] Opción no válida. Seleccione una opción del 1 al 6.")


if __name__ == "__main__":
    main()
