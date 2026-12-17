"""Errores del negocio compartidos por todos los módulos."""


class ErrorAplicacion(Exception):
    mensaje = "Ocurrió un error."

    def __init__(self, mensaje: str | None = None):
        super().__init__(mensaje or self.mensaje)


class ErrorValidacion(ErrorAplicacion):
    def __init__(self, campos: dict[str, list[str]]):
        super().__init__("Datos no válidos.")
        self.campos = campos


class NoEncontrado(ErrorAplicacion):
    mensaje = "El recurso solicitado no existe."


class Conflicto(ErrorAplicacion):
    mensaje = "La operación entra en conflicto con un dato existente."


class ErrorPersistencia(ErrorAplicacion):
    mensaje = "No fue posible acceder a la base de datos."
