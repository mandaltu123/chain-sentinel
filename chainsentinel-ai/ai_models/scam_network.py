from typing import Dict, List

import networkx as nx


def detect_scam_clusters(edges: List[Dict]) -> Dict:
    graph = nx.Graph()
    for edge in edges:
        graph.add_edge(edge["from"], edge["to"], weight=edge.get("weight", 1))

    components = list(nx.connected_components(graph))
    clusters = [list(component) for component in components if len(component) >= 3]

    return {
        "clusters": clusters,
        "cluster_count": len(clusters),
        "summary": "Coordinated wallet clusters detected" if clusters else "No scam clusters",
    }
