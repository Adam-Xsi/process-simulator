import re
import simulation

def parse_command(text):
    temp = re.search(r'temperature\s*(\d+)', text)
    pressure = re.search(r'pressure\s*(\d+)', text)
    time_val = re.search(r'time\s*(\d+)', text)
    flow = re.search(r'flow\s*(\d+)', text)
    return {
        'temperature': float(temp.group(1)) + 273 if temp else 673,
        'pressure': float(pressure.group(1)) if pressure else 50,
        'time': float(time_val.group(1)) if time_val else 60,
        'gas_flow': float(flow.group(1)) if flow else 100
    }

def main():
    print("SI Terminal - Semiconductor Interface")
    print("Example: temperature 500 pressure 50 time 60 flow 100")
    while True:
        text = input("> ")
        if text.strip().lower() == "exit":
            break
        params = parse_command(text)
        etch = simulation.etch_rate(
            params['temperature'],
            params['pressure'],
            params['time'],
            params['gas_flow']
        )
        dep = simulation.deposition_thickness(
            params['temperature'],
            params['pressure'],
            params['time'],
            params['gas_flow']
        )
        print(f"Etch rate: {etch:.4f} nm/s")
        print(f"Deposited thickness: {dep:.2f} nm")

if __name__ == "__main__":
    main()
