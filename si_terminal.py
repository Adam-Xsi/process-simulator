import re
import simulation

DEFAULTS = {'temperature': 673.0, 'pressure': 50.0, 'time': 60.0, 'gas_flow': 100.0}
KEYS = {'temperature': 'temperature', 'pressure': 'pressure', 'time': 'time', 'flow': 'gas_flow'}


def parse_command(text):
    """Read parameters from a command. Temperature is in Kelvin.

    Returns (params, unknown), where unknown lists words that were not understood.
    """
    params = dict(DEFAULTS)
    unknown = []
    tokens = text.lower().split()
    i = 0
    while i < len(tokens):
        word = tokens[i]
        name, eq, inline = word.partition('=')
        if name in KEYS:
            value = inline if eq else (tokens[i + 1] if i + 1 < len(tokens) else '')
            try:
                params[KEYS[name]] = float(value)
            except ValueError:
                unknown.append(f"{name} {value}".strip())
            if not eq:
                i += 1
        else:
            unknown.append(word)
        i += 1
    return params, unknown


def main():
    print("SI Terminal - Semiconductor Interface")
    print("Example: temperature 673 pressure 50 time 60 flow 100")
    print("Temperature in Kelvin, pressure in Pa, time in s, flow in sccm. Type exit to quit.")
    while True:
        try:
            text = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if text.strip().lower() == "exit":
            break
        if not text.strip():
            continue
        params, unknown = parse_command(text)
        if unknown:
            print("Ignored, not understood: " + ", ".join(unknown))
        args = (params['temperature'], params['pressure'], params['time'], params['gas_flow'])
        etch = simulation.etch_rate(*args)
        dep = simulation.deposition_thickness(*args)
        print(f"Etch rate: {etch:.4f} nm/s")
        print(f"Deposited thickness: {dep:.4f} nm")


if __name__ == "__main__":
    main()
