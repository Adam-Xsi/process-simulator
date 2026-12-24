import simulation

def test_etch_positive():
    rate = simulation.etch_rate(673, 50, 60, 100)
    assert rate > 0

def test_thickness_scales():
    t1 = simulation.deposition_thickness(673, 50, 60, 100)
    t2 = simulation.deposition_thickness(673, 50, 120, 100)
    assert abs(t2 - 2 * t1) < 1e-9
