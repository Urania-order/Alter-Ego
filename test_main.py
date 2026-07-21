import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture(autouse=True)
def clear_graph():
    """Autouse fixture to clear the global graph before and after each test."""
    memory_graph.clear()
    yield
    memory_graph.clear()

@pytest.fixture
def client():
    """Fixture to provide a TestClient instance."""
    return TestClient(app)

def test_root_endpoint_empty(client):
    """Test the root endpoint when the graph is empty."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node_endpoint(client):
    """Test adding a node to the memory graph."""
    # Add a new node
    response = client.get("/add/node1")
    assert response.status_code == 200
    assert response.json() == {"added": "node1"}

    # Verify that the graph now has 1 node and 0 edges via root
    root_response = client.get("/")
    assert root_response.status_code == 200
    assert root_response.json()["nodes"] == 1

def test_graph_endpoint(client):
    """Test retrieving graph data from the /graph endpoint."""
    # Initially the graph is empty
    response = client.get("/graph")
    assert response.status_code == 200
    assert response.json() == {"nodes": [], "edges": []}

    # Add some nodes
    client.get("/add/node1")
    client.get("/add/node2")

    # Get graph details
    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert "node1" in data["nodes"]
    assert "node2" in data["nodes"]
    assert len(data["nodes"]) == 2
    assert data["edges"] == []
