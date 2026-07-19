"""
Módulo: modelos/cliente.py
Clase Cliente — representa a un cliente registrado en el restaurante.
Utiliza el decorador @dataclass para generar automáticamente el constructor,
__repr__ y comparaciones, y añade validaciones mediante __post_init__.
"""

from dataclasses import dataclass


@dataclass
class Cliente:
    """
    Representa un cliente del restaurante.

    Atributos
    ---------
    identificacion : str
        Número de identificación único del cliente (ej. cédula, pasaporte).
    nombre : str
        Nombre completo del cliente.
    correo : str
        Correo electrónico de contacto (opcional, por defecto cadena vacía).
    """

    identificacion: str
    nombre: str
    correo: str = ""

    def __post_init__(self) -> None:
        """
        Validaciones adicionales que se ejecutan automáticamente
        después de que @dataclass construye el objeto.
        """
        if not self.identificacion or not self.identificacion.strip():
            raise ValueError("La identificación del cliente no puede estar vacía.")
        if not self.nombre or not self.nombre.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")
        self.identificacion = self.identificacion.strip()
        self.nombre = self.nombre.strip()
        self.correo = self.correo.strip()

    def mostrar_informacion(self) -> str:
        """
        Retorna una cadena legible con los datos del cliente.
        """
        correo_str = self.correo if self.correo else "No registrado"
        return (
            f"  Identificación : {self.identificacion}\n"
            f"  Nombre         : {self.nombre}\n"
            f"  Correo         : {correo_str}"
        )

    def __repr__(self) -> str:
        """Representación oficial del objeto para depuración."""
        return (
            f"Cliente(identificacion='{self.identificacion}', "
            f"nombre='{self.nombre}', correo='{self.correo}')"
        )
