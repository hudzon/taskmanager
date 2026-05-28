import pytest
from oauth2_provider.models import Application
from rest_framework.test import APIClient

from tasks.models import Task, Comment


def test_not_found_task(auth_client):
    resp = auth_client.get('/api/tasks/1/')
    assert resp.status_code == 404


@pytest.mark.django_db
def test_create_task(auth_client, another_user):
    resp = auth_client.post('/api/tasks/', {
        'title': 'Test task',
        'description': 'Desc',
        'assigned_to': another_user.id,
    }, format='json')
    assert resp.status_code == 201
    assert resp.data['title'] == 'Test task'
    assert resp.data['assigned_to_detail']['id'] == another_user.id


@pytest.mark.django_db
def test_task_list(auth_client, user):
    Task.objects.create(title='T1', created_by=user)
    resp = auth_client.get('/api/tasks/')
    assert resp.status_code == 200
    assert len(resp.data) >= 1


@pytest.mark.django_db
def test_assignee_can_mark_done(oauth_app, another_user, user, client_secret):
    task = Task.objects.create(title='Task', created_by=user,
                               assigned_to=another_user)
    # Получить токен для другого пользователя
    client2 = APIClient()
    app = Application.objects.first()
    resp = client2.post('/o/token/', {
        'grant_type': Application.GRANT_PASSWORD,
        'username': 'other',
        'password': 'testpass',
        'client_id': app.client_id,
        'client_secret': client_secret,
    })
    token2 = resp.json()['access_token']
    client2.credentials(HTTP_AUTHORIZATION=f'Bearer {token2}')
    resp = client2.patch(f'/api/tasks/{task.id}/', {'status': 'done'},
                         format='json')
    assert resp.status_code == 200
    task.refresh_from_db()
    assert task.status == 'done'

    resp = client2.patch(f'/api/tasks/{task.id}/', {'title': 'new title'},
                         format='json')
    assert resp.status_code == 403


@pytest.mark.django_db
def test_add_comment(auth_client, user):
    task = Task.objects.create(title='Task', created_by=user)
    resp = auth_client.post(f'/api/tasks/{task.id}/comments/',
                            {'text': 'Nice'},
                            format='json')
    assert resp.status_code == 201
    assert Comment.objects.count() == 1


@pytest.mark.django_db
def test_unauthorized_access(api_client):
    resp = api_client.get('/api/tasks/')
    assert resp.status_code == 401
