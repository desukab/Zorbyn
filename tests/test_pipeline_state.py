import pytest
from zorbyn.pipeline.state import *
def test_valid_transition(): assert transition(PipelineState.DISCOVERING,PipelineState.OBSERVING)
def test_invalid_transition():
    with pytest.raises(ValueError): transition(PipelineState.COMPLETE,PipelineState.DISCOVERING)
