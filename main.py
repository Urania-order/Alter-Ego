from fastapi import FastAPI
import networkx as nx

app = FastAPI()

memory_graph = nx.Graph()

@app.get("/")
def root():
    return {
        "status": "MemPalace AI active",
        "nodes": len(memory_graph.nodes),
        "edges": len(memory_graph.edges)
    }

@app.get("/add/{node}")
def add_node(node: str):
    memory_graph.add_node(node)
    return {"added": node}

@app.get("/graph")
def graph():
    return {
        "nodes": list(memory_graph.nodes),
        "edges": list(memory_graph.edges)
    }
