from datetime import date
from zorbyn.evaluation.experiment import Experiment,run_experiment

def test_experiment():
    r=run_experiment(Experiment("x",date(2023,1,1),lambda x:x+1),2); assert r.score==3
