"""Pruebas CRUD y aislamiento por usuario para sitios patrimoniales."""
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

Usuario = get_user_model()


class SitiosAPITests(APITestCase):
    def setUp(self):
        self.usuario_a = Usuario.objects.create_user(
            username="usuario_a", email="a@ejemplo.ec", password="PasswordSegura123!"
        )
        self.usuario_b = Usuario.objects.create_user(
            username="usuario_b", email="b@ejemplo.ec", password="PasswordSegura123!"
        )

    def _autenticar(self, usuario):
        resp = self.client.post(
            reverse("token-obtener"),
            {"username": usuario.username, "password": "PasswordSegura123!"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {resp.data['access']}")

    def test_crud_y_aislamiento_entre_usuarios(self):
        self._autenticar(self.usuario_a)
        url_lista = reverse("sitios-lista-crear")

        crear = self.client.post(
            url_lista,
            {
                "nombre": "Basílica del Voto Nacional",
                "categoria": "Arquitectura",
                "descripcion": "Templo neogótico en Quito.",
                "latitud": -0.2151,
                "longitud": -78.5082,
            },
            format="json",
        )
        self.assertEqual(crear.status_code, status.HTTP_201_CREATED)
        sitio_id = crear.data["id"]

        listar_a = self.client.get(url_lista)
        self.assertEqual(listar_a.status_code, status.HTTP_200_OK)
        self.assertEqual(len(listar_a.data), 1)

        self._autenticar(self.usuario_b)
        listar_b = self.client.get(url_lista)
        self.assertEqual(len(listar_b.data), 0)

        detalle_b = self.client.get(reverse("sitios-detalle", args=[sitio_id]))
        self.assertEqual(detalle_b.status_code, status.HTTP_404_NOT_FOUND)

        self._autenticar(self.usuario_a)
        parche = self.client.patch(
            reverse("sitios-detalle", args=[sitio_id]),
            {"categoria": "Patrimonio religioso"},
            format="json",
        )
        self.assertEqual(parche.status_code, status.HTTP_200_OK)
        self.assertEqual(parche.data["categoria"], "Patrimonio religioso")

        borrar = self.client.delete(reverse("sitios-detalle", args=[sitio_id]))
        self.assertEqual(borrar.status_code, status.HTTP_204_NO_CONTENT)
