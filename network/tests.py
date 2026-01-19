from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import NetworkNode


class NetworkNodeTests(APITestCase):
    def setUp(self):
        # Создаем тестового активного пользователя
        self.active_user = User.objects.create_user(
            username='active', password='password123', is_active=True
        )
        # Создаем тестового неактивного пользователя
        self.inactive_user = User.objects.create_user(
            username='inactive', password='password123', is_active=False
        )

        # Создаем тестовый объект сети
        self.node = NetworkNode.objects.create(
            name="Test Factory",
            email="factory@test.com",
            country="Russia",
            city="Moscow",
            street="Lenina",
            house_number="1",
            debt=1000.00
        )
        self.url = reverse('networknode-detail', args=[self.node.id])

    def test_access_denied_for_inactive_user(self):
        """Проверка: неактивный пользователь не имеет доступа к API."""
        self.client.force_authenticate(user=self.inactive_user)
        response = self.client.get(reverse('networknode-list'))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_access_granted_for_active_user(self):
        """Проверка: активный пользователь имеет доступ к API."""
        self.client.force_authenticate(user=self.active_user)
        response = self.client.get(reverse('networknode-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_debt_update_is_forbidden(self):
        """Проверка: поле 'debt' нельзя изменить через API (PATCH/PUT)."""
        self.client.force_authenticate(user=self.active_user)

        payload = {
            "name": "Updated Name",
            "debt": 0.00  # Пытаемся обнулить долг незаконно
        }

        response = self.client.patch(self.url, payload, format='json')

        # Статус должен быть 200 (успех), но долг в базе остаться прежним
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.node.refresh_from_db()
        self.assertEqual(float(self.node.debt), 1000.00)
        self.assertEqual(self.node.name, "Updated Name")
