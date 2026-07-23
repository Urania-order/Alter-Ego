import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    memory_graph.clear()
    yield

def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node_endpoint(client):
    response = client.get("/add/node1")
    assert response.status_code == 200
    assert response.json() == {"added": "node1"}

    # Перевіримо, чи дійсно нода додалась до графу через root
    root_response = client.get("/")
    assert root_response.status_code == 200
    assert root_response.json()["nodes"] == 1

def test_graph_endpoint(client):
    # Спочатку граф пустий
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Додамо ноду та перевіримо оновлений граф
    client.get("/add/node1")
    response2 = client.get("/graph")
    assert response2.status_code == 200
    assert response2.json() == {"nodes": ["node1"], "edges": []}
