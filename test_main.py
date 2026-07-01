import pytest
from fastapi.testclient import TestClient
from main import app, memory_graph

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_teardown():
    # Clear the graph before each test for isolation
    memory_graph.clear()
    yield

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

    # Check if node was actually added
    assert "test_node" in memory_graph.nodes

    # Check root status again
    response = client.get("/")
    assert response.json()["nodes"] == 1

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
    assert len(data["edges"]) == 0
