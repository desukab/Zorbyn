from __future__ import annotations
from datetime import datetime
def assert_no_future_data(cutoff:datetime,observations):
    future=[x for x in observations if x.observed_at>cutoff]
    if future: raise ValueError(f"look-ahead leakage: {len(future)} observations after cutoff")
    return True
