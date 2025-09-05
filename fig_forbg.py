import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.exp(-x)

plt.plot(x, y)
plt.xlabel("深さ")
plt.ylabel("治療効果")
plt.title("Exponential Decay")
plt.grid(False)
#plt.legend()
plt.savefig("exp_plot.png", dpi=300)