from datetime import datetime,timezone
from uuid import uuid4
import pytest
from zorbyn.domain.models import *
from zorbyn.domain.invariants import *
from shapely.geometry import Point
def test_bad_observation_rejected():
    x=Observation(uuid4(),datetime.now(timezone.utc),"s",quality=2)
    with pytest.raises(ValueError): validate_observation(x)
def test_bad_event_rejected():
    x=Event(uuid4(),EventType.UNKNOWN,datetime(2025,1,2),datetime(2025,1,1),.5,(uuid4(),))
    with pytest.raises(ValueError): validate_event(x)
