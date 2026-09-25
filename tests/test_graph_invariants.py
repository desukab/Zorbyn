import pytest
from zorbyn.reality.graph import RealityGraph
from zorbyn.reality.invariants import validate_graph
def test_empty_graph_is_valid(): validate_graph(RealityGraph())
