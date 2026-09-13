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
    assert response.json() == {
        "status": "MemPalace AI active",
        "nodes": 0,
        "edges": 0
    }

def test_add_node_endpoint(client):
    response = client.get("/add/concept_1")
    assert response.status_code == 200
    assert response.json() == {"added": "concept_1"}

    # Verify root endpoint reflects updated node count
    root_res = client.get("/")
    assert root_res.json()["nodes"] == 1

def test_graph_endpoint(client):
    client.get("/add/node_a")
    client.get("/add/node_b")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert set(data["nodes"]) == {"node_a", "node_b"}
    assert data["edges"] == []
