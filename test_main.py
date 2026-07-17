import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

@pytest.fixture
def client():
    """Fixture for FastAPI TestClient."""
    return TestClient(app)

@pytest.fixture(autouse=True)
def clear_graph():
    """Autouse fixture to clear the memory_graph before/after each test for isolation."""
    memory_graph.clear()
    yield
    memory_graph.clear()

def test_root_initial(client):
    """Test root endpoint with an empty graph."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "MemPalace AI active"
    assert data["nodes"] == 0
    assert data["edges"] == 0

def test_add_node(client):
    """Test adding a node to the graph."""
    node_name = "UserNode"
    response = client.get(f"/add/{node_name}")
    assert response.status_code == 200
    assert response.json() == {"added": node_name}

    # Verify that it is now present in the root endpoint
    root_resp = client.get("/")
    assert root_resp.json()["nodes"] == 1

def test_graph_endpoint(client):
    """Test /graph endpoint returning current nodes and edges."""
    # Ensure starting clean
    resp = client.get("/graph")
    assert resp.status_code == 200
    assert resp.json() == {"nodes": [], "edges": []}

    # Add two nodes
    client.get("/add/NodeA")
    client.get("/add/NodeB")

    # Retrieve graph again
    resp_updated = client.get("/graph")
    assert resp_updated.status_code == 200
    data = resp_updated.json()
    assert "NodeA" in data["nodes"]
    assert "NodeB" in data["nodes"]
    assert len(data["nodes"]) == 2
    assert data["edges"] == []
