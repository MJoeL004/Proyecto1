"""Casos de uso de registro y autenticación."""
from apps.cuentas.dominio import DatosRegistro, validar_datos_registro
from apps.nucleo.excepciones import Conflicto


class RegistrarUsuario:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, datos: DatosRegistro):
        validar_datos_registro(datos)
        username = datos.username.strip()
        email = datos.email.strip().lower()

        if self.repositorio.existe_username(username):
            raise Conflicto("Ya existe un usuario con ese nombre.")

        return self.repositorio.crear_usuario(
            username=username,
            email=email,
            password=datos.password,
        )
