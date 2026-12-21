from datetime import timedelta
from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCas
from .models import Consulta, Profissional

User = get_user_model()


class APIConsultasTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            password="testpassword123",
        )
        # Obtém o token JWT e configura o header padrão de autorização
        token_res = self.client.post(
            "/api/token/",
            {"username": "tester", "password": "testpassword123"},
            format="json",
        )
        self.token = token_res.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token}")

        self.profissional = Profissional.objects.create(
            nome_social="Dra. Ana Silva",
            profissao="Psicóloga",
            endereco="Rua das Flores, 123",
            contato="(82) 99999-0000",
        )
        self.data_futura = timezone.now() + timedelta(days=2)

    def test_acesso_sem_autenticacao_retorna_401(self):
        self.client.credentials()  # Remove o token
        res = self.client.get("/api/profissionais/")
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_crud_profissional(self):
        # Create
        payload = {
            "nome_social": "Dr. João Souza",
            "profissao": "Médico",
            "endereco": "Av. Brasil, 456",
            "contato": "(82) 98888-1111",
        }
        create_res = self.client.post("/api/profissionais/", payload, format="json")
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        prof_id = create_res.data["id"]

        # Read / List
        list_res = self.client.get("/api/profissionais/")
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(list_res.data), 2)

        # Update
        update_res = self.client.patch(
            f"/api/profissionais/{prof_id}/",
            {"profissao": "Cardiologista"},
            format="json",
        )
        self.assertEqual(update_res.status_code, status.HTTP_200_OK)
        self.assertEqual(update_res.data["profissao"], "Cardiologista")

        # Delete
        del_res = self.client.delete(f"/api/profissionais/{prof_id}/")
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_validacao_profissional_invalido(self):
        res = self.client.post(
            "/api/profissionais/",
            {
                "nome_social": "A",
                "profissao": "Médico",
                "endereco": "Rua X",
                "contato": "12",
            },
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_crud_consulta_e_filtro_por_profissional(self):
        # Create
        payload = {
            "data": self.data_futura.isoformat(),
            "profissional": self.profissional.id,
        }
        create_res = self.client.post("/api/consultas/", payload, format="json")
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        consulta_id = create_res.data["id"]

        # Filtro por profissional_id
        filter_res = self.client.get(
            f"/api/consultas/?profissional_id={self.profissional.id}"
        )
        self.assertEqual(filter_res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(filter_res.data), 1)
        self.assertEqual(filter_res.data[0]["profissional"], self.profissional.id)

        # Update
        nova_data = (timezone.now() + timedelta(days=5)).isoformat()
        update_res = self.client.patch(
            f"/api/consultas/{consulta_id}/",
            {"data": nova_data},
            format="json",
        )
        self.assertEqual(update_res.status_code, status.HTTP_200_OK)

        # Delete
        del_res = self.client.delete(f"/api/consultas/{consulta_id}/")
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_consulta_data_passada_retorna_400(self):
        data_passada = (timezone.now() - timedelta(days=1)).isoformat()
        res = self.client.post(
            "/api/consultas/",
            {"data": data_passada, "profissional": self.profissional.id},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)