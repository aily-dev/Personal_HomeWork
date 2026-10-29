from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class AuthenticationApiTests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='existing-user',
            email='existing@example.com',
            password='SecurePassword123!',
        )

    def test_register_creates_user_without_returning_password(self):
        response = self.client.post(reverse('users-register'), {
            'username': 'new-user',
            'email': 'new@example.com',
            'password': 'SecurePassword123!',
            'password2': 'SecurePassword123!',
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = get_user_model().objects.get(username='new-user')
        self.assertTrue(user.check_password('SecurePassword123!'))
        self.assertNotIn('password', response.data)
        self.assertNotIn('password2', response.data)

    def test_register_rejects_duplicate_username_and_email(self):
        response = self.client.post(reverse('users-register'), {
            'username': 'existing-user',
            'email': 'another@example.com',
            'password': 'SecurePassword123!',
            'password2': 'SecurePassword123!',
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('username', response.data)

        response = self.client.post(reverse('users-register'), {
            'username': 'another-user',
            'email': 'existing@example.com',
            'password': 'SecurePassword123!',
            'password2': 'SecurePassword123!',
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_register_rejects_different_passwords(self):
        response = self.client.post(reverse('users-register'), {
            'username': 'new-user',
            'email': 'new@example.com',
            'password': 'SecurePassword123!',
            'password2': 'DifferentPassword123!',
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password2', response.data)

    def test_login_returns_access_and_refresh_tokens(self):
        response = self.client.post(reverse('users-login'), {
            'username': 'existing-user',
            'password': 'SecurePassword123!',
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_refresh_returns_new_access_token(self):
        login_response = self.client.post(reverse('users-login'), {
            'username': 'existing-user',
            'password': 'SecurePassword123!',
        })
        response = self.client.post(reverse('users-refresh'), {
            'refresh': login_response.data['refresh'],
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

    def test_current_user_requires_authentication(self):
        response = self.client.get(reverse('users-current'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_current_user_returns_authenticated_user(self):
        login_response = self.client.post(reverse('users-login'), {
            'username': 'existing-user',
            'password': 'SecurePassword123!',
        })
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {login_response.data['access']}"
        )
        response = self.client.get(reverse('users-current'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'existing-user')
        self.assertEqual(response.data['email'], 'existing@example.com')
