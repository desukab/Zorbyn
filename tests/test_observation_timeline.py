from datetime import datetime,timezone
from zorbyn.observation.timeline import ObservationPoint,ObservationTimeline
def test_nearest_and_gap():
    z=timezone.utc
    t=ObservationTimeline([ObservationPoint(datetime(2024,1,1,tzinfo=z),"a"),ObservationPoint(datetime(2024,5,1,tzinfo=z),"b")])
    assert t.nearest(datetime(2024,2,1,tzinfo=z)).observation_id=="a"
    assert len(t.gaps(30))==1
