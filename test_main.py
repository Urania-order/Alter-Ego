from fastapi.testclient import TestClient
import pytest
from main import app, memory_graph

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    memory_graph.clear()

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "MemPalace AI active",
        "nodes": 0,
        "edges": 0
    }

def test_add_node():
    response = client.get("/add/test_node")
    assert response.status_code == 200
    assert response.json() == {"added": "test_node"}

    # Verify it was added
    response = client.get("/")
    assert response.json()["nodes"] == 1

def test_get_graph():
    client.get("/add/node1")
    client.get("/add/node2")
    response = client.get("/graph")
    assert response.status_code == 200
    assert "node1" in response.json()["nodes"]
    assert "node2" in response.json()["nodes"]
    assert len(response.json()["nodes"]) == 2
