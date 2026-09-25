from __future__ import annotations
from contextlib import contextmanager
from time import perf_counter
from dataclasses import dataclass
@dataclass(frozen=True)
class Timing:
    name:str
    seconds:float
@contextmanager
def timed(name:str):
    start=perf_counter(); holder={}
    try: yield holder
    finally: holder["timing"]=Timing(name,perf_counter()-start)
