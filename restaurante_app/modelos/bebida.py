"""
Módulo: modelos/bebida.py
Clase Bebida — hereda de Producto e incorpora atributos específicos
como tamaño y tipo de envase. Demuestra el principio O (Abierto/Cerrado)
y el principio L (Sustitución de Liskov) de SOLID.
"""

from modelos.producto import Producto


class Bebida(Producto):
    """
    Representa una bebida del restaurante.
    Hereda de Producto y añade atributos propios: tamaño y tipo_envase.
    Un objeto Bebida puede tratarse como un Producto sin generar errores.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamaño: str,
        tipo_envase: str
    ) -> None:
        """
        Constructor de Bebida.
        Reutiliza el constructor de la clase padre (Producto) para los
        atributos comunes y añade los atributos propios de la bebida.

        Parámetros
        ----------
        codigo, nombre, categoria, precio : heredados de Producto
        tamaño : str
            Capacidad o presentación (ej. 500 ml, 1 L, Mediano).
        tipo_envase : str
            Tipo de envase (ej. Botella, Lata, Vaso).
        """
        super().__init__(codigo, nombre, categoria, precio)
        self._tamaño = tamaño
        self._tipo_envase = tipo_envase

    # ---------- Propiedades específicas de Bebida ----------

    @property
    def tamaño(self) -> str:
        """Devuelve el tamaño de la bebida."""
        return self._tamaño

    @tamaño.setter
    def tamaño(self, valor: str) -> None:
        """Modifica el tamaño validando que no esté vacío."""
        if not valor or not valor.strip():
            raise ValueError("El tamaño de la bebida no puede estar vacío.")
        self._tamaño = valor.strip()

    @property
    def tipo_envase(self) -> str:
        """Devuelve el tipo de envase de la bebida."""
        return self._tipo_envase

    @tipo_envase.setter
    def tipo_envase(self, valor: str) -> None:
        """Modifica el tipo de envase validando que no esté vacío."""
        if not valor or not valor.strip():
            raise ValueError("El tipo de envase no puede estar vacío.")
        self._tipo_envase = valor.strip()

    # ---------- Sobrescritura de método ----------

    def mostrar_informacion(self) -> str:
        """
        Sobrescribe mostrar_informacion() para incluir los datos
        específicos de la bebida (tamaño y tipo de envase).
        El servicio invoca este método de forma polimórfica,
        sin necesidad de conocer el tipo concreto del objeto.
        """
        info_base = super().mostrar_informacion()
        return (
            f"{info_base}\n"
            f"  Tamaño     : {self._tamaño}\n"
            f"  Envase     : {self._tipo_envase}"
        )

    def __repr__(self) -> str:
        """Representación oficial que incluye los atributos propios."""
        return (
            f"Bebida(codigo='{self._codigo}', nombre='{self._nombre}', "
            f"categoria='{self._categoria}', precio={self._precio}, "
            f"tamaño='{self._tamaño}', tipo_envase='{self._tipo_envase}')"
        )
