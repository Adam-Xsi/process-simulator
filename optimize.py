import scipy.optimize
import simulation

def find_temperature(target_thickness):
    def objective(temp):
        return abs(simulation.deposition_thickness(temp, 50, 60, 100) - target_thickness)
    result = scipy.optimize.minimize_scalar(objective, bounds=(300, 800), method="bounded")
    return result.x

if __name__ == "__main__":
    temp = find_temperature(0.01)
    print(f"Optimal temperature: {temp:.1f} K")
