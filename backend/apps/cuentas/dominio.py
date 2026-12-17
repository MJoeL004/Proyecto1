"""Entidad de dominio y reglas de validación para cuentas de usuario."""
from dataclasses import dataclass

from apps.nucleo.excepciones import ErrorValidacion


@dataclass(frozen=True)
class DatosRegistro:
    username: str
    email: str
    password: str


def validar_datos_registro(datos: DatosRegistro) -> None:
    errores: dict[str, list[str]] = {}
    if not datos.username.strip():
        errores["username"] = ["Este campo es obligatorio."]
    if not datos.email.strip() or "@" not in datos.email:
        errores["email"] = ["Ingresa un correo electrónico válido."]
    if len(datos.password) < 8:
        errores["password"] = ["La contraseña debe tener al menos 8 caracteres."]
    if errores:
        raise ErrorValidacion(errores)
