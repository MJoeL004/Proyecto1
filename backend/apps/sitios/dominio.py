"""Modelo de dominio y validaciones para sitios patrimoniales."""
from dataclasses import dataclass

from apps.nucleo.excepciones import ErrorValidacion

LATITUD_MIN = -90.0
LATITUD_MAX = 90.0
LONGITUD_MIN = -180.0
LONGITUD_MAX = 180.0


@dataclass
class SitioPatrimonial:
    id: int | None
    propietario_id: int
    nombre: str
    categoria: str
    descripcion: str
    latitud: float
    longitud: float
    foto_url: str | None = None
    creado_en: str | None = None
    actualizado_en: str | None = None


def validar_coordenadas(latitud: float, longitud: float) -> None:
    errores: dict[str, list[str]] = {}
    if not (LATITUD_MIN <= latitud <= LATITUD_MAX):
        errores["latitud"] = [f"Debe estar entre {LATITUD_MIN} y {LATITUD_MAX}."]
    if not (LONGITUD_MIN <= longitud <= LONGITUD_MAX):
        errores["longitud"] = [f"Debe estar entre {LONGITUD_MIN} y {LONGITUD_MAX}."]
    if errores:
        raise ErrorValidacion(errores)
