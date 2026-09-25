from datetime import date
from zorbyn.evaluation.split import TemporalSplit,validate_cutoff

def test_temporal_split_prevents_future_leakage():
    s=TemporalSplit(date(2022,12,31),date(2023,12,31),date(2024,12,31))
    assert validate_cutoff(s,date(2022,6,1))=="train"
    assert validate_cutoff(s,date(2023,6,1))=="validation"
    assert validate_cutoff(s,date(2025,1,1))=="future"
