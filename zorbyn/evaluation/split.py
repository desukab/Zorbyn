from __future__ import annotations
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class TemporalSplit:
    train_end: date
    validation_end: date
    test_end: date

def validate_cutoff(split:TemporalSplit, observation_date:date)->str:
    if observation_date<=split.train_end:return "train"
    if observation_date<=split.validation_end:return "validation"
    if observation_date<=split.test_end:return "test"
    return "future"
