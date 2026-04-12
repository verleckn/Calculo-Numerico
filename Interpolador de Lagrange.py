import numpy as np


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


x = np.array([50, 100, 140, 200])
fx = np.array([65, 75, 80, 89])
x_est = 175

Px = inter_Lagran(x, fx, x_est)

print("Px = %.5f para x = %i" % (Px, x_est))
