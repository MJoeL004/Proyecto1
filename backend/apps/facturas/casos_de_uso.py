"""Casos de uso de facturación por usuario."""
from decimal import Decimal

from apps.facturas.dominio import IVA_DEFECTO, LineaFactura


def _mapear_lineas(items_data: list[dict]) -> list[LineaFactura]:
    return [
        LineaFactura(
            descripcion=item["descripcion"],
            cantidad=Decimal(str(item["cantidad"])),
            precio_unitario=Decimal(str(item["precio_unitario"])),
        )
        for item in items_data
    ]


class ListarFacturasUsuario:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int):
        return self.repositorio.listar_por_usuario(usuario_id)


class ObtenerFacturaUsuario:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, factura_id: int):
        return self.repositorio.obtener_de_usuario(usuario_id, factura_id)


class CrearFactura:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, datos: dict, comprobante=None):
        lineas = _mapear_lineas(datos.get("items", []))
        tasa_iva = Decimal(str(datos.get("tasa_iva", IVA_DEFECTO)))
        return self.repositorio.crear(
            usuario_id=usuario_id,
            numero=datos["numero"],
            cliente_nombre=datos["cliente_nombre"],
            cliente_identificacion=datos.get("cliente_identificacion", ""),
            tasa_iva=tasa_iva,
            lineas=lineas,
            comprobante=comprobante,
        )


class ActualizarFactura:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, factura_id: int, datos: dict, comprobante=None):
        lineas = _mapear_lineas(datos["items"]) if "items" in datos else None
        return self.repositorio.actualizar(
            usuario_id=usuario_id,
            factura_id=factura_id,
            datos=datos,
            lineas=lineas,
            comprobante=comprobante,
        )


class EliminarFactura:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def ejecutar(self, usuario_id: int, factura_id: int):
        return self.repositorio.eliminar(usuario_id=usuario_id, factura_id=factura_id)
