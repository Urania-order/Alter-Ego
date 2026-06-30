import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture
def client():
    """Fixture to provide a TestClient for the FastAPI app."""
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Autouse fixture to clear the memory graph before each test for isolation."""
    memory_graph.clear()

def test_root(client):
    """Test the root endpoint for status and graph summary."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "MemPalace AI active",
        "nodes": 0,
        "edges": 0
    }

def test_add_node(client):
    """Test adding a node to the memory graph."""
    node_name = "thinking_process"
    response = client.get(f"/add/{node_name}")
    assert response.status_code == 200
    assert response.json() == {"added": node_name}

    # Verify the node exists in the graph
    assert node_name in memory_graph.nodes

    # Verify the root endpoint reflects the change
    root_response = client.get("/")
    assert root_response.json()["nodes"] == 1

def test_graph_data(client):
    """Test retrieving the full graph data."""
    nodes = ["alpha", "beta"]
    for node in nodes:
        client.get(f"/add/{node}")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert sorted(data["nodes"]) == sorted(nodes)
    assert data["edges"] == []
