import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture
def client():
    """Fixture to provide a TestClient instance."""
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Autouse fixture to clear the memory graph before and after each test."""
    memory_graph.clear()
    yield
    memory_graph.clear()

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
    node_name = "test_node"
    response = client.get(f"/add/{node_name}")
    assert response.status_code == 200
    assert response.json() == {"added": node_name}

    # Verify root endpoint reflects the change
    root_response = client.get("/")
    assert root_response.status_code == 200
    assert root_response.json()["nodes"] == 1

def test_graph_endpoint(client):
    """Test retrieving graph data."""
    # Add multiple nodes
    client.get("/add/node1")
    client.get("/add/node2")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert set(data["nodes"]) == {"node1", "node2"}
    assert data["edges"] == []
