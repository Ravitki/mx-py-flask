import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health_route(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b'OK'

def test_time_route(client):
    response = client.get('/time')
    assert response.status_code == 200
    assert response.get_json() == {"time": "now"}
