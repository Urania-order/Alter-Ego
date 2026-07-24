import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture(autouse=True)
def clear_graph():
    memory_graph.clear()
    yield
    memory_graph.clear()

@pytest.fixture
def client():
    return TestClient(app)

def test_root_endpoint_empty(client):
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

    # Check root reflects the node
    response_root = client.get("/")
    assert response_root.json()["nodes"] == 1

def test_graph_endpoint(client):
    # Verify graph starts empty
    response_graph = client.get("/graph")
    assert response_graph.status_code == 200
    assert response_graph.json() == {"nodes": [], "edges": []}

    # Add a node and check graph
    client.get("/add/NodeB")
    response_graph = client.get("/graph")
    assert response_graph.json() == {"nodes": ["NodeB"], "edges": []}
