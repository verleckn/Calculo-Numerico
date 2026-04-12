import numpy as np
import matplotlib.pyplot as plt


def inter_Lagran(X, Y, x_est):
    n = np.size(X) - 1
    Px = 0

    for i in range(0, n + 1):
        Li = 1
        for j in range(0, n + 1):
            if j != i:
                Li *= (x_est - X[j]) / (X[i] - X[j])
        Px += Y[i] * Li
    return Px


x = np.array([100, 200, 300, 400])
fx = np.array([12.1, 13, 14.2, 15.9])
x_est = 250

Px = inter_Lagran(x, fx, x_est)

print(
    "Logo, o coeficiente de expansão térmica para T = %i °C será aproximadamente %.2f × 10^-6/°C."
    % (x_est, Px)
)


eixox = np.linspace(100, 400, 100)

plt.figure(figsize=(10, 6))


plt.scatter(
    x,
    fx,
    color="red",
)


plt.plot(
    eixox,
    inter_Lagran(x, fx, eixox),
    "--",
    color="red",
)


plt.title("Expansão (10^-6/°C) versus Temperatura (°C)")
plt.grid(True, which="both", linestyle=":", alpha=0.7)

plt.tight_layout()
plt.show()
