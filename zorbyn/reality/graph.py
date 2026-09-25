from __future__ import annotations
from dataclasses import dataclass,field
from typing import Any
@dataclass
class RealityNode:
    node_id:str
    kind:str
    attributes:dict[str,Any]=field(default_factory=dict)
@dataclass
class RealityEdge:
    source:str
    relation:str
    target:str
    confidence:float=1.0
    evidence_ids:list[str]=field(default_factory=list)
class RealityGraph:
    def __init__(self): self.nodes={}; self.edges=[]
    def add_node(self,node:RealityNode)->None: self.nodes[node.node_id]=node
    def add_edge(self,edge:RealityEdge)->None:
        if edge.source not in self.nodes or edge.target not in self.nodes: raise KeyError("both edge endpoints must exist")
        self.edges.append(edge)
    def neighbors(self,node_id:str,relation:str|None=None)->list[RealityNode]:
        ids=[e.target for e in self.edges if e.source==node_id and (relation is None or e.relation==relation)]
        return [self.nodes[i] for i in ids]
