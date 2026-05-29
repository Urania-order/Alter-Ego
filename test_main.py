import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Clear the global memory_graph before each test."""
    memory_graph.clear()

def test_root():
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

    # Verify it's actually in the graph
    assert "test_node" in memory_graph.nodes

def test_graph():
    # Add some nodes first
    client.get("/add/node1")
    client.get("/add/node2")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert "node1" in data["nodes"]
    assert "node2" in data["nodes"]
    assert len(data["nodes"]) == 2
    assert data["edges"] == []
