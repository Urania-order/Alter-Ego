from fastapi.testclient import TestClient
from main import app, memory_graph

client = TestClient(app)

def test_read_root():
    # Reset graph for test consistency if needed,
    # but since it's a new process/import it should be empty
    memory_graph.clear()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "MemPalace AI active",
        "nodes": 0,
        "edges": 0
    }

def test_add_node():
    memory_graph.clear()
    node_name = "test_node"
    response = client.get(f"/add/{node_name}")
    assert response.status_code == 200
    assert response.json() == {"added": node_name}
    assert node_name in memory_graph.nodes

def test_get_graph():
    memory_graph.clear()
    nodes = ["node1", "node2"]
    for node in nodes:
        client.get(f"/add/{node}")

    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert set(data["nodes"]) == set(nodes)
    assert data["edges"] == []
