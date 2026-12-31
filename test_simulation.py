import simulation

def test_etch_positive():
    rate = simulation.etch_rate(673, 50, 60, 100)
    assert rate > 0

def test_thickness_scales():
    t1 = simulation.deposition_thickness(673, 50, 60, 100)
    t2 = simulation.deposition_thickness(673, 50, 120, 100)
    assert abs(t2 - 2 * t1) < 1e-9


def test_terminal_reads_temperature_as_kelvin():
    import si_terminal
    params, unknown = si_terminal.parse_command("temperature 673 pressure 50 time 60 flow 100")
    assert unknown == []
    assert params == {"temperature": 673.0, "pressure": 50.0, "time": 60.0, "gas_flow": 100.0}
    direct = simulation.etch_rate(673, 50, 60, 100)
    parsed = simulation.etch_rate(params["temperature"], params["pressure"], params["time"], params["gas_flow"])
    assert parsed == direct


def test_terminal_accepts_decimals_and_reports_unknown_words():
    import si_terminal
    params, unknown = si_terminal.parse_command("temperature 400.5")
    assert params["temperature"] == 400.5
    _, unknown = si_terminal.parse_command("temp 400")
    assert unknown == ["temp", "400"]
