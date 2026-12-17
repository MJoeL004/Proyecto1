"""Pruebas CRUD y cálculo de totales para facturas."""
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

Usuario = get_user_model()


class FacturasAPITests(APITestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="cajero_1", email="cajero@ejemplo.ec", password="PasswordSegura123!"
        )
        resp = self.client.post(
            reverse("token-obtener"),
            {"username": "cajero_1", "password": "PasswordSegura123!"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {resp.data['access']}")

    def test_crear_factura_y_calcular_totales(self):
        url = reverse("facturas-lista-crear")
        payload = {
            "numero": "FAC-001-000001",
            "cliente_nombre": "Consumidor Final",
            "cliente_identificacion": "9999999999999",
            "tasa_iva": "0.15",
            "items": [
                {
                    "descripcion": "Servicio de guía",
                    "cantidad": "2.00",
                    "precio_unitario": "50.00",
                }
            ],
        }
        res = self.client.post(url, payload, format="json")
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Decimal(str(res.data["subtotal"])), Decimal("100.00"))
        self.assertEqual(Decimal(str(res.data["impuesto"])), Decimal("15.00"))
        self.assertEqual(Decimal(str(res.data["total"])), Decimal("115.00"))
