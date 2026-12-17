"""Acceso a datos para la gestión de usuarios."""
from django.contrib.auth import get_user_model
from django.db import IntegrityError

from apps.nucleo.excepciones import Conflicto
from apps.nucleo.persistencia import traducir_errores

Usuario = get_user_model()


class RepositorioUsuariosDjango:
    def existe_username(self, username: str) -> bool:
        with traducir_errores():
            return Usuario.objects.filter(username__iexact=username).exists()

    def crear_usuario(self, username: str, email: str, password: str):
        with traducir_errores():
            try:
                return Usuario.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                )
            except IntegrityError as error:
                raise Conflicto("Ya existe un usuario con ese nombre.") from error
