from __future__ import annotations
from zorbyn.observation.policy import QualityPolicy
from zorbyn.pipeline.result import PipelineResult
class ObservationEngine:
    def __init__(self,policy:QualityPolicy|None=None): self.policy=policy or QualityPolicy()
    def process(self,observations):
        obs=list(observations); usable=[x for x in obs if self.policy.accept(x.quality,x.cloud_cover)]
        warnings=[]
        if not obs:warnings.append("no_observations")
        if obs and not usable:warnings.append("no_usable_observations")
        status="blocked" if not obs or not usable else "ready"
        return PipelineResult(status,len(obs),len(usable),0,0,tuple(warnings))
