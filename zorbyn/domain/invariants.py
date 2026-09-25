from __future__ import annotations
from datetime import datetime
from zorbyn.domain.models import Observation,Signal,Event,Evidence
def validate_observation(x:Observation)->Observation:
    if not 0<=x.quality<=1: raise ValueError("observation quality must be in [0,1]")
    if x.cloud_cover is not None and not 0<=x.cloud_cover<=100: raise ValueError("cloud cover must be in [0,100]")
    return x
def validate_signal(x:Signal)->Signal:
    if not 0<=x.confidence<=1: raise ValueError("signal confidence must be in [0,1]")
    if x.magnitude<0: raise ValueError("signal magnitude cannot be negative")
    return x
def validate_event(x:Event)->Event:
    if not 0<=x.confidence<=1: raise ValueError("event confidence must be in [0,1]")
    if x.end_at is not None and x.end_at<x.start_at: raise ValueError("event end precedes start")
    if not x.signal_ids: raise ValueError("event requires at least one signal")
    return x
def validate_evidence(x:Evidence)->Evidence:
    if not x.source or not x.locator: raise ValueError("evidence requires source and locator")
    if not 0<=x.confidence<=1: raise ValueError("evidence confidence must be in [0,1]")
    return x
