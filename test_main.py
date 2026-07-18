import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture(scope="module")
def client():
    """Provides a TestClient for testing the FastAPI application."""
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Ensures that the global networkx memory_graph is cleared before each test."""
    memory_graph.clear()

def test_root_initial(client):
    """Tests the root endpoint when the graph is empty."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node(client):
    """Tests adding a node to the memory graph."""
    response = client.get("/add/NodeA")
    assert response.status_code == 200
    assert response.json() == {"added": "NodeA"}

    # Verify that the node is now in the root response count
    response_root = client.get("/")
    assert response_root.status_code == 200
    assert response_root.json()["nodes"] == 1

def test_get_graph(client):
    """Tests retrieving the graph layout/data."""
    # First, verify empty graph
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Add a node
    client.get("/add/NodeX")

    # Retrieve and verify non-empty graph
    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert data["nodes"] == ["NodeX"]
    assert data["edges"] == []
