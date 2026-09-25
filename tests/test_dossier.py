from zorbyn.research.dossier import ResearchDossier

def test_dossier_completeness():
    d=ResearchDossier("x",observations=[{}],events=[{}],evidence=[{}]); assert d.completeness()==1
