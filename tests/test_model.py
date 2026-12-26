from rezaei_model import CONSTRUCTS, CountryAssessment

def test_44_indicators():
    assert sum(len(v[1]) for v in CONSTRUCTS.values()) == 44
    assert len(CONSTRUCTS) == 7

def test_report():
    a = CountryAssessment("X", {k: [3]*len(v[1]) for k, v in CONSTRUCTS.items()})
    assert a.overall() == 3.0
    assert "Rezaei Model" in a.report()
