from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from apiserver.api.models import Member, User
import json
from parameterized import parameterized

data = {
                "username": "registrationtc", 
                "email": "unittest@email.com",
                "password1": "correct-horse-battery-staple",
                "password2": "correct-horse-battery-staple",
                "first_name": "John",
                "last_name": "Doe",
                "preferred_name": "John",

                # need to fake this for updating progress
                "request_id": "lol"
        }


class RegistrationTests(APITestCase):
    def setUp(self):
        self.url = reverse('rest_name_register')
        # TODO: expose data to be used for E2E testing from a webclient
        self.data = data
        # TODO: match with config
        self.allowed_ip = '24.66.110.96'

    def test_success(self):
        """Ensure we can create a new account object."""
        response = self.client.post(
                self.url, 
                self.data, 
                format='json', 
                HTTP_X_REAL_IP=self.allowed_ip
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(username=self.data['username'])
        assert user is not None
        assert Member.objects.get(user=user) is not None

    def test_allowed_ip_wrong(self):
        """Ensure creation only allowed when HTTP_X_REAL_IP header matched IP in whitelist"""
        response = self.client.post(
                self.url, 
                self.data, 
                format='json', 
                HTTP_X_REAL_IP="0.0.0.0"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @parameterized.expand([(f"{key} is missing", key, status.HTTP_400_BAD_REQUEST) for key in data.keys() if key != 'request_id'])
    def test_malformed_data(self, name, inp, expected):
        """Delete specific properties from data and confirm it is not accepted by API"""
        copy = self.data.copy()
        del copy[inp]
        response = self.client.post(
                self.url, 
                copy, 
                format='json', 
                HTTP_X_REAL_IP=self.allowed_ip
        )
        self.assertEqual(response.status_code, expected)


class AuthEndpointTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='login.user',
            email='login@example.com',
            password='correct-horse-battery-staple',
            first_name='Login',
            last_name='User',
        )
        self.member = Member.objects.create(
            user=self.user,
            first_name='Login',
            last_name='User',
            preferred_name='Login',
        )

    def test_login_returns_token_key(self):
        response = self.client.post(
            reverse('rest_login'),
            {
                'username': 'login.user',
                'password': 'correct-horse-battery-staple',
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('key', response.data)
        self.assertTrue(response.data['key'])

    def test_login_rejects_bad_password(self):
        response = self.client.post(
            reverse('rest_login'),
            {
                'username': 'login.user',
                'password': 'wrong-password',
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.data)

    def test_token_authenticated_user_route_returns_current_user_shape(self):
        login_response = self.client.post(
            reverse('rest_login'),
            {
                'username': 'login.user',
                'password': 'correct-horse-battery-staple',
            },
            format='json',
        )
        token = login_response.data['key']

        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token)
        response = self.client.get(reverse('user'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['username'], 'login.user')
        self.assertEqual(response.data['member']['preferred_name'], 'Login')

    def test_frontend_auth_route_names_resolve(self):
        self.assertEqual(reverse('rest_login'), '/rest-auth/login/')
        self.assertEqual(reverse('spaceport_auth'), '/spaceport-auth/login/')
        self.assertEqual(reverse('rest_logout'), '/rest-auth/logout/')
        self.assertEqual(reverse('rest_password_reset'), '/password/reset/')
        self.assertEqual(reverse('password_reset_confirm'), '/password/reset/confirm/')
        self.assertEqual(reverse('rest_password_change'), '/password/change/')
        self.assertEqual(reverse('rest_name_register'), '/registration/')
        self.assertEqual(reverse('user'), '/user/')
