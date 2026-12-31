import math
import re
import simulation

def parse_command(text):
    params = {'temperature': 673, 'pressure': 50, 'time': 60, 'gas_flow': 100}
    aliases = {'temperature': 'temperature', 'pressure': 'pressure', 'time': 'time', 'flow': 'gas_flow'}
    pattern = re.compile(
        r'(temperature|pressure|time|flow)\s*=?\s*'
        r'([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)(?=\s|$)',
        re.IGNORECASE,
    )
    text = text.strip()
    if not text:
        raise ValueError('Enter at least one parameter, for example: temperature 673')
    pos = 0
    seen = set()
    while pos < len(text):
        match = pattern.match(text, pos)
        if not match:
            raise ValueError('Invalid input. Use temperature (K), pressure, time and flow followed by numbers.')
        key = aliases[match.group(1).lower()]
        value = float(match.group(2))
        if key in seen:
            raise ValueError(f'Duplicate parameter: {match.group(1).lower()}')
        if not math.isfinite(value) or value < 0 or (key == 'temperature' and value == 0):
            raise ValueError('Values must be finite and nonnegative; temperature must be greater than 0 K.')
        seen.add(key)
        params[key] = value
        pos = match.end()
        while pos < len(text) and text[pos].isspace():
            pos += 1
    return params

def main():
    print("SI Terminal - Semiconductor Interface")
    print("Example: temperature 500 pressure 50 time 60 flow 100")
    print("Temperature is in Kelvin (K).")
    while True:
        try:
            text = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if text.strip().lower() == "exit":
            break
        try:
            params = parse_command(text)
        except ValueError as error:
            print(f"Error: {error}")
            continue
        args = (params['temperature'], params['pressure'], params['time'], params['gas_flow'])
        etch = simulation.etch_rate(*args)
        dep = simulation.deposition_thickness(*args)
        print(f"Etch rate: {etch:.4f} nm/s")
        print(f"Deposited thickness: {dep:.4f} nm")

if __name__ == "__main__":
    main()
