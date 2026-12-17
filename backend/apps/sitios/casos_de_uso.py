"""Casos de uso para gestionar sitios patrimoniales."""
from apps.sitios.dominio import validar_coordenadas


class ListarSitiosUsuario:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int):
        return self.repositorio.listar_por_usuario(usuario_id)


class ObtenerSitioUsuario:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, sitio_id: int):
        return self.repositorio.obtener_de_usuario(usuario_id, sitio_id)


class CrearSitioPatrimonial:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, datos: dict, foto=None):
        validar_coordenadas(datos["latitud"], datos["longitud"])
        return self.repositorio.crear(usuario_id=usuario_id, datos=datos, foto=foto)


class ActualizarSitioPatrimonial:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(
        self, usuario_id: int, sitio_id: int, datos: dict, foto=None, limpiar_foto: bool = False
    ):
        latitud = datos.get("latitud")
        longitud = datos.get("longitud")
        if latitud is not None or longitud is not None:
            actual = self.repositorio.obtener_de_usuario(usuario_id, sitio_id)
            validar_coordenadas(
                latitud if latitud is not None else actual.latitud,
                longitud if longitud is not None else actual.longitud,
            )
        return self.repositorio.actualizar(
            usuario_id=usuario_id,
            sitio_id=sitio_id,
            datos=datos,
            foto=foto,
            limpiar_foto=limpiar_foto,
        )


class EliminarSitioPatrimonial:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, sitio_id: int):
        return self.repositorio.eliminar(usuario_id=usuario_id, sitio_id=sitio_id)
