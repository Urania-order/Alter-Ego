import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Clear the graph before each test to ensure isolation."""
    memory_graph.clear()

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node():
    node_name = "test_node"
    response = client.get(f"/add/{node_name}")
    assert response.status_code == 200
    assert response.json() == {"added": node_name}

    # Check if node is actually in the graph
    assert node_name in memory_graph.nodes

    # Check root again
    response = client.get("/")
    assert response.json()["nodes"] == 1

def test_graph_endpoint():
    # Initially empty
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Add nodes
    client.get("/add/A")
    client.get("/add/B")

    response = client.get("/graph")
    data = response.json()
    assert "A" in data["nodes"]
    assert "B" in data["nodes"]
    assert len(data["nodes"]) == 2
