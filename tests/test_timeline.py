from datetime import datetime,timezone
from zorbyn.events.timeline import EventTimeline,TimelineEntry
def test_timeline_orders():
    t=EventTimeline(); z=timezone.utc
    t.add(TimelineEntry(datetime(2024,1,2,tzinfo=z),"2","x",.8,"b"))
    t.add(TimelineEntry(datetime(2024,1,1,tzinfo=z),"1","x",.9,"a"))
    assert [x.event_id for x in t.ordered()]==["1","2"]
