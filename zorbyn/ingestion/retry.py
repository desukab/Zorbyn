from __future__ import annotations
import time
from collections.abc import Callable
def retry(operation:Callable, attempts:int=3, delay:float=.5):
    if attempts<1: raise ValueError("attempts must be >= 1")
    last=None
    for n in range(attempts):
        try:return operation()
        except Exception as exc:
            last=exc
            if n+1<attempts: time.sleep(delay*(2**n))
    raise last
