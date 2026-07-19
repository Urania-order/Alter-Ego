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
    memory_graph.clear()

def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node_endpoint(client):
    response = client.get("/add/Node1")
    assert response.status_code == 200
    assert response.json() == {"added": "Node1"}

    # Verify state after adding
    response_root = client.get("/")
    assert response_root.json()["nodes"] == 1

def test_graph_endpoint(client):
    # Ensure starting clean
    response_empty = client.get("/graph")
    assert response_empty.status_code == 200
    assert response_empty.json() == {"nodes": [], "edges": []}

    # Add nodes and check graph
    client.get("/add/Node1")
    client.get("/add/Node2")

    response_graph = client.get("/graph")
    assert response_graph.status_code == 200
    data = response_graph.json()
    assert "Node1" in data["nodes"]
    assert "Node2" in data["nodes"]
    assert len(data["nodes"]) == 2
    assert data["edges"] == []
