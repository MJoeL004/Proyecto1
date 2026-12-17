"""Pruebas de registro, autenticación JWT y perfil de usuario."""
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

Usuario = get_user_model()


class CuentasAPITests(APITestCase):
    def test_registro_y_login_jwt_y_perfil(self):
        url_registro = reverse("cuenta-registro")
        respuesta_reg = self.client.post(
            url_registro,
            {
                "username": "guia_quito",
                "email": "guia@ejemplo.ec",
                "password": "PasswordSegura123!",
            },
            format="json",
        )
        self.assertEqual(respuesta_reg.status_code, status.HTTP_201_CREATED)

        url_token = reverse("token-obtener")
        respuesta_tok = self.client.post(
            url_token,
            {"username": "guia_quito", "password": "PasswordSegura123!"},
            format="json",
        )
        self.assertEqual(respuesta_tok.status_code, status.HTTP_200_OK)
        access = respuesta_tok.data["access"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        url_perfil = reverse("cuenta-perfil")
        respuesta_per = self.client.get(url_perfil)
        self.assertEqual(respuesta_per.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta_per.data["username"], "guia_quito")
