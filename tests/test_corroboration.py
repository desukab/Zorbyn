from zorbyn.change.corroboration import assess
def test_agreement(): assert assess({"s1":.8,"s2":.75}).conflict is False
def test_conflict(): assert assess({"s1":.9,"s2":.2}).conflict is True
