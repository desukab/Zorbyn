from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import Callable,Sequence,Any
@dataclass(frozen=True)
class Experiment:
    name:str
    cutoff:date
    evaluator:Callable[[Any],float]
@dataclass(frozen=True)
class ExperimentResult:
    name:str
    cutoff:date
    score:float
    metadata:dict[str,str]
def run_experiment(exp:Experiment,dataset:Any,metadata:dict[str,str]|None=None)->ExperimentResult:
    return ExperimentResult(exp.name,exp.cutoff,float(exp.evaluator(dataset)),metadata or {})
