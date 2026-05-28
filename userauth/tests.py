import pytest
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_user_registration(api_client):
    resp = api_client.post('/api/auth/register/', {
        'username': 'freshuser',
        'email': 'fresh@example.com',
        'password': 'Str0ngP@ss',
    }, format='json')
    assert resp.status_code == 201
    assert User.objects.filter(username='freshuser').exists()
