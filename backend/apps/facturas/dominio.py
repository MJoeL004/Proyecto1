"""Reglas de dominio y cálculo de totales para facturas."""
from dataclasses import dataclass
from decimal import Decimal

from apps.nucleo.excepciones import ErrorValidacion

IVA_DEFECTO = Decimal("0.15")


@dataclass
class LineaFactura:
    descripcion: str
    cantidad: Decimal
    precio_unitario: Decimal

    @property
    def subtotal(self) -> Decimal:
        return (self.cantidad * self.precio_unitario).quantize(Decimal("0.01"))


def calcular_montos(
    lineas: list[LineaFactura], tasa_iva: Decimal = IVA_DEFECTO
) -> tuple[Decimal, Decimal, Decimal]:
    if not lineas:
        raise ErrorValidacion({"items": ["Debe incluir al menos un ítem en la factura."]})

    subtotal = Decimal("0.00")
    for idx, linea in enumerate(lineas):
        errores_linea: list[str] = []
        if not linea.descripcion.strip():
            errores_linea.append("La descripción es obligatoria.")
        if linea.cantidad <= Decimal("0"):
            errores_linea.append("La cantidad debe ser mayor que 0.")
        if linea.precio_unitario < Decimal("0"):
            errores_linea.append("El precio unitario no puede ser negativo.")
        if errores_linea:
            raise ErrorValidacion({f"items[{idx}]": errores_linea})
        subtotal += linea.subtotal

    subtotal = subtotal.quantize(Decimal("0.01"))
    impuesto = (subtotal * tasa_iva).quantize(Decimal("0.01"))
    total = (subtotal + impuesto).quantize(Decimal("0.01"))
    return subtotal, impuesto, total
