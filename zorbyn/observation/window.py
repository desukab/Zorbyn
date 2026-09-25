from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime,timedelta
@dataclass(frozen=True)
class ObservationWindow:
    start:datetime
    end:datetime
    max_cloud:float=20.0
    def contains(self,when:datetime)->bool:return self.start<=when<=self.end
    @classmethod
    def around(cls,center:datetime,days:int=30,max_cloud:float=20.0):
        return cls(center-timedelta(days=days),center+timedelta(days=days),max_cloud)
