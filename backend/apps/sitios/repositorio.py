"""Repositorio ORM para sitios patrimoniales."""
from django.db import DatabaseError

from apps.nucleo.excepciones import NoEncontrado
from apps.nucleo.persistencia import traducir_errores
from apps.sitios.dominio import SitioPatrimonial
from apps.sitios.models import SitioPatrimonialModelo


def _a_entidad(modelo: SitioPatrimonialModelo) -> SitioPatrimonial:
    return SitioPatrimonial(
        id=modelo.id,
        propietario_id=modelo.propietario_id,
        nombre=modelo.nombre,
        categoria=modelo.categoria,
        descripcion=modelo.descripcion,
        latitud=modelo.latitud,
        longitud=modelo.longitud,
        foto_url=modelo.foto.url if modelo.foto else None,
        creado_en=modelo.creado_en.isoformat() if modelo.creado_en else None,
        actualizado_en=modelo.actualizado_en.isoformat() if modelo.actualizado_en else None,
    )


class RepositorioSitiosDjango:
    def listar_por_usuario(self, usuario_id: int) -> list[SitioPatrimonial]:
        with traducir_errores():
            qs = SitioPatrimonialModelo.objects.filter(propietario_id=usuario_id)
            return [_a_entidad(item) for item in qs]

    def obtener_de_usuario(self, usuario_id: int, sitio_id: int) -> SitioPatrimonial:
        with traducir_errores():
            try:
                modelo = SitioPatrimonialModelo.objects.get(
                    id=sitio_id, propietario_id=usuario_id
                )
            except SitioPatrimonialModelo.DoesNotExist as error:
                raise NoEncontrado("El sitio patrimonial no existe.") from error
            return _a_entidad(modelo)

    def crear(self, usuario_id: int, datos: dict, foto=None) -> SitioPatrimonial:
        with traducir_errores():
            modelo = SitioPatrimonialModelo(
                propietario_id=usuario_id,
                nombre=datos["nombre"].strip(),
                categoria=datos["categoria"].strip(),
                descripcion=datos.get("descripcion", "").strip(),
                latitud=datos["latitud"],
                longitud=datos["longitud"],
                foto=foto,
            )
            modelo.save()
            return _a_entidad(modelo)

    def actualizar(
        self, usuario_id: int, sitio_id: int, datos: dict, foto=None, limpiar_foto: bool = False
    ) -> SitioPatrimonial:
        with traducir_errores():
            try:
                modelo = SitioPatrimonialModelo.objects.get(
                    id=sitio_id, propietario_id=usuario_id
                )
            except SitioPatrimonialModelo.DoesNotExist as error:
                raise NoEncontrado("El sitio patrimonial no existe.") from error

            for campo in ("nombre", "categoria", "descripcion", "latitud", "longitud"):
                if campo in datos:
                    valor = datos[campo]
                    setattr(modelo, campo, valor.strip() if isinstance(valor, str) else valor)

            if limpiar_foto:
                if modelo.foto:
                    modelo.foto.delete(save=False)
                modelo.foto = None
            elif foto is not None:
                if modelo.foto:
                    modelo.foto.delete(save=False)
                modelo.foto = foto

            modelo.save()
            return _a_entidad(modelo)

    def eliminar(self, usuario_id: int, sitio_id: int) -> None:
        with traducir_errores():
            try:
                modelo = SitioPatrimonialModelo.objects.get(
                    id=sitio_id, propietario_id=usuario_id
                )
            except SitioPatrimonialModelo.DoesNotExist as error:
                raise NoEncontrado("El sitio patrimonial no existe.") from error
            if modelo.foto:
                modelo.foto.delete(save=False)
            modelo.delete()
