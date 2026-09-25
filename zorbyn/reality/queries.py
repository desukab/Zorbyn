from __future__ import annotations
from dataclasses import dataclass
from .graph import RealityGraph,RealityNode
@dataclass(frozen=True)
class QueryResult:
    nodes:list[RealityNode]
    count:int

def find_by_kind(graph:RealityGraph,kind:str)->QueryResult:
    nodes=[n for n in graph.nodes.values() if n.kind==kind]
    return QueryResult(nodes,len(nodes))

def connected(graph:RealityGraph,source:str,relation:str)->QueryResult:
    return QueryResult(graph.neighbors(source,relation),len(graph.neighbors(source,relation)))
