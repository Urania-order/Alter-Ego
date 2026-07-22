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

def test_root_endpoint_initially_empty(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node_endpoint(client):
    response = client.get("/add/NodeA")
    assert response.status_code == 200
    assert response.json() == {"added": "NodeA"}

    # Verify via root endpoint that nodes are counted
    response_root = client.get("/")
    assert response_root.status_code == 200
    assert response_root.json()["nodes"] == 1

def test_graph_endpoint(client):
    # Initially graph should be empty
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Add two nodes
    client.get("/add/Node1")
    client.get("/add/Node2")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert sorted(data["nodes"]) == ["Node1", "Node2"]
    assert data["edges"] == []
