"""Errores del dominio: no conocen HTTP ni ningún framework."""


class ErrorDominio(Exception):
    """Base de los errores de negocio; `detalle` es el mensaje para el usuario."""

    def __init__(self, detalle: str):
        super().__init__(detalle)
        self.detalle = detalle


class ErrorValidacion(ErrorDominio):
    """Los datos de la solicitud no cumplen una regla de negocio."""


class Conflicto(ErrorDominio):
    """La operación choca con el estado actual (sin hueco, cita ya cancelada...)."""


class NoEncontrado(ErrorDominio):
    """El recurso pedido no existe."""
