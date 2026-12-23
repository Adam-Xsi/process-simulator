import matplotlib.pyplot as plt
import simulation

temps = list(range(300, 601, 10))
rates = [simulation.etch_rate(t, 50, 60, 100) for t in temps]

plt.figure(figsize=(8, 5))
plt.plot(temps, rates, marker='o', linewidth=2)
plt.xlabel("Temperature (K)")
plt.ylabel("Etch rate (nm/s)")
plt.title("Etch Rate vs Temperature")
plt.grid(True)
plt.tight_layout()
plt.savefig("etch_rate_plot.png")
plt.show()
