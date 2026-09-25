from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
@dataclass(frozen=True)
class ObservationPair:
    before_id:str; after_id:str; before_at:datetime; after_at:datetime
    @property
    def elapsed_days(self)->float:return (self.after_at-self.before_at).total_seconds()/86400
def make_pair(before,after)->ObservationPair:
    if after.observed_at<=before.observed_at: raise ValueError("after observation must be later")
    return ObservationPair(str(before.observation_id),str(after.observation_id),before.observed_at,after.observed_at)
