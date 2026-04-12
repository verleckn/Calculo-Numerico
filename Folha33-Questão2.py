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


x = np.array([10, 20, 40, 50])
fx = np.array([2.1, 4.3, 8.7, 10.7])
x_est = 35

Px = inter_Lagran(x, fx, x_est)

print(
    "Logo, a resistência elétrica para L = %i m será aproximadamente %.2f Ω."
    % (x_est, Px)
)


eixox = np.linspace(10, 50, 120)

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


plt.title("Resistência (Ω) versus Comprimento (m)")
plt.grid(True, which="both", linestyle=":", alpha=0.7)

plt.tight_layout()
plt.show()
