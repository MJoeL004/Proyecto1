"""Acceso a datos para facturas y sus ítems."""
from decimal import Decimal

from django.db import IntegrityError, transaction

from apps.nucleo.excepciones import Conflicto, NoEncontrado
from apps.nucleo.persistencia import traducir_errores
from apps.facturas.dominio import LineaFactura, calcular_montos
from apps.facturas.models import FacturaModelo, ItemFacturaModelo


class RepositorioFacturasDjango:
    def listar_por_usuario(self, usuario_id: int):
        with traducir_errores():
            return list(
                FacturaModelo.objects.filter(propietario_id=usuario_id).prefetch_related(
                    "items"
                )
            )

    def obtener_de_usuario(self, usuario_id: int, factura_id: int) -> FacturaModelo:
        with traducir_errores():
            try:
                return FacturaModelo.objects.prefetch_related("items").get(
                    id=factura_id, propietario_id=usuario_id
                )
            except FacturaModelo.DoesNotExist as error:
                raise NoEncontrado("La factura no existe.") from error

    def crear(
        self,
        usuario_id: int,
        numero: str,
        cliente_nombre: str,
        cliente_identificacion: str,
        tasa_iva: Decimal,
        lineas: list[LineaFactura],
        comprobante=None,
    ) -> FacturaModelo:
        subtotal, impuesto, total = calcular_montos(lineas, tasa_iva=tasa_iva)
        with traducir_errores():
            try:
                with transaction.atomic():
                    factura = FacturaModelo.objects.create(
                        propietario_id=usuario_id,
                        numero=numero.strip(),
                        cliente_nombre=cliente_nombre.strip(),
                        cliente_identificacion=cliente_identificacion.strip(),
                        tasa_iva=tasa_iva,
                        subtotal=subtotal,
                        impuesto=impuesto,
                        total=total,
                        comprobante=comprobante,
                    )
                    ItemFacturaModelo.objects.bulk_create(
                        [
                            ItemFacturaModelo(
                                factura=factura,
                                descripcion=linea.descripcion.strip(),
                                cantidad=linea.cantidad,
                                precio_unitario=linea.precio_unitario,
                                subtotal=linea.subtotal,
                            )
                            for linea in lineas
                        ]
                    )
                return self.obtener_de_usuario(usuario_id, factura.id)
            except IntegrityError as error:
                raise Conflicto(
                    "Ya existe una factura con ese número para este usuario."
                ) from error

    def actualizar(
        self,
        usuario_id: int,
        factura_id: int,
        datos: dict,
        lineas: list[LineaFactura] | None = None,
        comprobante=None,
    ) -> FacturaModelo:
        with traducir_errores():
            factura = self.obtener_de_usuario(usuario_id, factura_id)
            try:
                with transaction.atomic():
                    if "numero" in datos:
                        factura.numero = datos["numero"].strip()
                    if "cliente_nombre" in datos:
                        factura.cliente_nombre = datos["cliente_nombre"].strip()
                    if "cliente_identificacion" in datos:
                        factura.cliente_identificacion = datos[
                            "cliente_identificacion"
                        ].strip()
                    if "estado" in datos:
                        factura.estado = datos["estado"]
                    if "tasa_iva" in datos:
                        factura.tasa_iva = datos["tasa_iva"]
                    if comprobante is not None:
                        if factura.comprobante:
                            factura.comprobante.delete(save=False)
                        factura.comprobante = comprobante

                    if lineas is not None:
                        subtotal, impuesto, total = calcular_montos(
                            lineas, tasa_iva=factura.tasa_iva
                        )
                        factura.subtotal = subtotal
                        factura.impuesto = impuesto
                        factura.total = total
                        factura.items.all().delete()
                        ItemFacturaModelo.objects.bulk_create(
                            [
                                ItemFacturaModelo(
                                    factura=factura,
                                    descripcion=linea.descripcion.strip(),
                                    cantidad=linea.cantidad,
                                    precio_unitario=linea.precio_unitario,
                                    subtotal=linea.subtotal,
                                )
                                for linea in lineas
                            ]
                        )
                    elif "tasa_iva" in datos:
                        lineas_actuales = [
                            LineaFactura(
                                descripcion=item.descripcion,
                                cantidad=item.cantidad,
                                precio_unitario=item.precio_unitario,
                            )
                            for item in factura.items.all()
                        ]
                        subtotal, impuesto, total = calcular_montos(
                            lineas_actuales, tasa_iva=factura.tasa_iva
                        )
                        factura.subtotal = subtotal
                        factura.impuesto = impuesto
                        factura.total = total

                    factura.save()
                return self.obtener_de_usuario(usuario_id, factura.id)
            except IntegrityError as error:
                raise Conflicto(
                    "Ya existe una factura con ese número para este usuario."
                ) from error

    def eliminar(self, usuario_id: int, factura_id: int) -> None:
        with traducir_errores():
            factura = self.obtener_de_usuario(usuario_id, factura_id)
            if factura.comprobante:
                factura.comprobante.delete(save=False)
            factura.delete()
