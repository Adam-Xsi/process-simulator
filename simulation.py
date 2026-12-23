import math

def etch_rate(temperature, pressure, time, gas_flow):
    # Упрощённая модель скорости травления
    # temperature в Кельвинах, pressure в Па, time в секундах, gas_flow в sccm
    k = 0.02  # константа скорости реакции
    activation_energy = 0.5  # эВ
    rate = k * gas_flow * math.exp(-activation_energy / (8.617e-5 * temperature))
    rate *= math.sqrt(pressure / 100)  # зависимость от давления
    return rate

def deposition_thickness(temperature, pressure, time, gas_flow):
    # Упрощённая модель осаждения слоя
    rate = etch_rate(temperature, pressure, time, gas_flow) * 0.3
    thickness = rate * time
    return thickness

def main():
    # Параметры по умолчанию
    temperature = 400 + 273  # 400°C в Кельвинах
    pressure = 50  # Па
    time = 60  # секунд
    gas_flow = 100  # sccm

    etch = etch_rate(temperature, pressure, time, gas_flow)
    dep = deposition_thickness(temperature, pressure, time, gas_flow)

    print(f"Скорость травления: {etch:.4f} нм/с")
    print(f"Толщина осаждённого слоя: {dep:.2f} нм")

if __name__ == "__main__":
    main()
