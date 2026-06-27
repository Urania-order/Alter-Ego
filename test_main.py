import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    memory_graph.clear()

def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "MemPalace AI active",
        "nodes": 0,
        "edges": 0
    }

def test_add_node(client):
    response = client.get("/add/test_node")
    assert response.status_code == 200
    assert response.json() == {"added": "test_node"}

def test_graph(client):
    # First, verify it's empty
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Add a node
    client.get("/add/test_node")

    # Verify it now has the node
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": ["test_node"], "edges": []}
