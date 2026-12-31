import math

def etch_rate(temperature, pressure, time, gas_flow):
    # Simplified etch rate model
    # The rate is instantaneous; time affects deposited thickness only.
    # temperature in Kelvin, pressure in Pa, time in seconds, gas_flow in sccm
    k = 0.02  # rate constant
    activation_energy = 0.5  # eV
    rate = k * gas_flow * math.exp(-activation_energy / (8.617e-5 * temperature))
    rate *= math.sqrt(pressure / 100)  # pressure dependence
    return rate

def deposition_thickness(temperature, pressure, time, gas_flow):
    # Simplified deposition model
    rate = etch_rate(temperature, pressure, time, gas_flow) * 0.3
    thickness = rate * time
    return thickness

def main():
    # Default parameters
    temperature = 400 + 273  # 400 C in Kelvin
    pressure = 50  # Па
    time = 60  # секунд
    gas_flow = 100  # sccm

    etch = etch_rate(temperature, pressure, time, gas_flow)
    dep = deposition_thickness(temperature, pressure, time, gas_flow)

    print(f"Etch rate: {etch:.4f} nm/s")
    print(f"Deposited thickness: {dep:.4f} nm")

if __name__ == "__main__":
    main()
