"""
Módulo: servicios/restaurante.py
Clase Restaurante — capa de servicio que administra las colecciones de
productos y clientes. Aplica el principio S (Responsabilidad Única):
su única responsabilidad es registrar, validar y listar registros.

Aplica polimorfismo al listar productos: invoca mostrar_informacion()
sobre cada objeto sin preguntar si es Producto o Bebida.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Servicio principal que gestiona productos y clientes del restaurante.
    Mantiene una única lista de productos que puede contener tanto objetos
    Producto como objetos Bebida (herencia + polimorfismo).
    """

    def __init__(self) -> None:
        """
        Inicializa las colecciones vacías.
        No se crean objetos quemados en el código; todo se recibe desde main.py.
        """
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    # ================================================================
    # Gestión de productos (Producto y Bebida en una sola lista)
    # ================================================================

    def registrar_producto(self, producto: Producto) -> None:
        """
        Agrega un objeto Producto (o Bebida) a la colección.
        Previamente valida que el código no esté repetido.

        Parámetros
        ----------
        producto : Producto
            Objeto ya creado mediante su constructor.
        """
        if self.existe_producto(producto.codigo):
            raise ValueError(
                f"Ya existe un producto con el código '{producto.codigo}'."
            )
        self._productos.append(producto)

    def listar_productos(self) -> list[Producto]:
        """Devuelve la lista completa de productos registrados."""
        return self._productos

    def buscar_producto_por_codigo(self, codigo: str) -> Producto | None:
        """
        Busca un producto por su código exacto (ignora mayúsculas/minúsculas).
        Retorna el objeto si lo encuentra, o None si no existe.
        """
        codigo_busqueda = codigo.strip().lower()
        for producto in self._productos:
            if producto.codigo.lower() == codigo_busqueda:
                return producto
        return None

    def existe_producto(self, codigo: str) -> bool:
        """Retorna True si ya existe un producto con el código indicado."""
        return self.buscar_producto_por_codigo(codigo) is not None

    # ================================================================
    # Gestión de clientes
    # ================================================================

    def registrar_cliente(self, cliente: Cliente) -> None:
        """
        Agrega un objeto Cliente a la colección.
        Previamente valida que la identificación no esté repetida.

        Parámetros
        ----------
        cliente : Cliente
            Objeto ya creado mediante el constructor de @dataclass.
        """
        if self.existe_cliente(cliente.identificacion):
            raise ValueError(
                f"Ya existe un cliente con la identificación '{cliente.identificacion}'."
            )
        self._clientes.append(cliente)

    def listar_clientes(self) -> list[Cliente]:
        """Devuelve la lista completa de clientes registrados."""
        return self._clientes

    def buscar_cliente_por_identificacion(self, identificacion: str) -> Cliente | None:
        """
        Busca un cliente por su identificación exacta (ignora mayúsculas/minúsculas).
        Retorna el objeto si lo encuentra, o None si no existe.
        """
        id_busqueda = identificacion.strip().lower()
        for cliente in self._clientes:
            if cliente.identificacion.lower() == id_busqueda:
                return cliente
        return None

    def existe_cliente(self, identificacion: str) -> bool:
        """Retorna True si ya existe un cliente con la identificación indicada."""
        return self.buscar_cliente_por_identificacion(identificacion) is not None

    # ================================================================
    # Propiedades de solo lectura (cantidades)
    # ================================================================

    @property
    def cantidad_productos(self) -> int:
        """Cantidad de productos registrados (incluye Producto y Bebida)."""
        return len(self._productos)

    @property
    def cantidad_clientes(self) -> int:
        """Cantidad de clientes registrados."""
        return len(self._clientes)
