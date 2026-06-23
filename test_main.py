import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Clear the memory_graph before each test."""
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

    # Verify node is in the graph
    response = client.get("/")
    assert response.json()["nodes"] == 1

def test_get_graph(client):
    client.get("/add/node1")
    client.get("/add/node2")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert "node1" in data["nodes"]
    assert "node2" in data["nodes"]
    assert len(data["nodes"]) == 2
    assert data["edges"] == []
