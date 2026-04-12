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


x = np.array([20, 40, 80])
fx = np.array([4.19, 4.22, 4.29])
x_est = 55

Px = inter_Lagran(x, fx, x_est)

print(
    "Logo, o calor específico para T = %i °C será aproximadamente %.2f kJ/(kg*K)."
    % (x_est, Px)
)


eixox = np.linspace(20, 80, 60)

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


plt.title("cp (kJ/(kg*K)) versus Temperatura (°C)")
plt.grid(True, which="both", linestyle=":", alpha=0.7)

plt.tight_layout()
plt.show()
