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


x = np.array([8, 12, 18, 22])
fx = np.array([0.20, 0.27, 0.18, 0.14])
x_est = 16

Px = inter_Lagran(x, fx, x_est)

print(
    "Logo, a concentração de poluente às %i h será aproximadamente %.2f mg/L."
    % (x_est, Px)
)


eixox = np.linspace(8, 22, 60)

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


plt.title("Concentração (mg/L) versus Tempo (h)")
plt.grid(True, which="both", linestyle=":", alpha=0.7)

plt.tight_layout()
plt.show()
