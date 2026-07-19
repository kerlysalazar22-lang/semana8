"""
Módulo: modelos/producto.py
Clase Producto — clase base que representa un producto general del restaurante.
Define los atributos comunes (código, nombre, categoría, precio) y el método
mostrar_informacion(), que las clases hijas pueden sobrescribir.
"""


class Producto:
    """
    Representa un producto general del restaurante.
    Es la clase base de la jerarquía de productos; Bebida hereda de ella.
    """

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        """
        Constructor de Producto.

        Parámetros
        ----------
        codigo : str
            Código único del producto.
        nombre : str
            Nombre descriptivo del producto.
        categoria : str
            Categoría a la que pertenece (ej. Platos fuertes, Entradas).
        precio : float
            Precio de venta; debe ser mayor que cero.
        """
        self._codigo = codigo
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio

    # ---------- Propiedades ----------

    @property
    def codigo(self) -> str:
        """Devuelve el código del producto."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        """Modifica el código validando que no esté vacío."""
        if not valor or not valor.strip():
            raise ValueError("El código del producto no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del producto."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Modifica el nombre validando que no esté vacío."""
        if not valor or not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def categoria(self) -> str:
        """Devuelve la categoría del producto."""
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        """Modifica la categoría validando que no esté vacía."""
        if not valor or not valor.strip():
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = valor.strip()

    @property
    def precio(self) -> float:
        """Devuelve el precio del producto."""
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        """Modifica el precio validando que sea mayor que cero."""
        if valor <= 0:
            raise ValueError("El precio del producto debe ser mayor que cero.")
        self._precio = float(valor)

    # ---------- Métodos de comportamiento ----------

    def mostrar_informacion(self) -> str:
        """
        Retorna una cadena legible con los datos del producto.
        Las clases hijas pueden sobrescribir este método para añadir
        información propia sin alterar el flujo del servicio.
        """
        return (
            f"  Código     : {self._codigo}\n"
            f"  Nombre     : {self._nombre}\n"
            f"  Categoría  : {self._categoria}\n"
            f"  Precio     : ${self._precio:.2f}"
        )

    def __repr__(self) -> str:
        """Representación oficial del objeto para depuración."""
        return (
            f"Producto(codigo='{self._codigo}', nombre='{self._nombre}', "
            f"categoria='{self._categoria}', precio={self._precio})"
        )
