from zorbyn.reality.graph import RealityGraph,RealityNode
from zorbyn.reality.queries import find_by_kind

def test_find_by_kind():
    g=RealityGraph(); g.add_node(RealityNode("a","asset")); g.add_node(RealityNode("e","event")); assert find_by_kind(g,"asset").count==1
