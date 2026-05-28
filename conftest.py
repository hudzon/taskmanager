import pytest
from django.contrib.auth import get_user_model
from oauth2_provider.models import Application
from rest_framework.test import APIClient

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(username='testuser', password='testpass')


@pytest.fixture
def another_user(db):
    return User.objects.create_user(username='other', password='testpass')


@pytest.fixture
def client_secret():
    return 'test_client_secret'


@pytest.fixture
def oauth_app(db, client_secret):
    return Application.objects.create(
        name='TestApp',
        client_secret=client_secret,
        client_type=Application.CLIENT_CONFIDENTIAL,
        authorization_grant_type=Application.GRANT_PASSWORD,
    )


@pytest.fixture
def token(api_client, user, oauth_app, client_secret):
    resp = api_client.post('/o/token/', {
        'grant_type': Application.GRANT_PASSWORD,
        'username': user.username,
        'password': 'testpass',
        'client_id': oauth_app.client_id,
        'client_secret': client_secret,
    })
    assert 'access_token' in resp.json(), resp.json()
    return resp.json()['access_token']


@pytest.fixture
def auth_client(api_client, token):
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
    return api_client
