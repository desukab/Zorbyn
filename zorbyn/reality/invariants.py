from __future__ import annotations
from zorbyn.reality.graph import RealityGraph,RealityNode,RealityEdge
def validate_graph(graph:RealityGraph)->None:
    ids={n.node_id for n in graph.nodes}
    if len(ids)!=len(graph.nodes): raise ValueError("duplicate reality node id")
    for e in graph.edges:
        if e.source_id not in ids or e.target_id not in ids: raise ValueError("dangling reality edge")
