import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Clear the memory graph before each test to ensure isolation."""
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
    node_name = "test_node"
    response = client.get(f"/add/{node_name}")
    assert response.status_code == 200
    assert response.json() == {"added": node_name}

    # Verify node was added
    assert node_name in memory_graph.nodes

def test_graph():
    # Initially empty
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Add some nodes
    client.get("/add/node1")
    client.get("/add/node2")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert "node1" in data["nodes"]
    assert "node2" in data["nodes"]
    assert len(data["nodes"]) == 2
