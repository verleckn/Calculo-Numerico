import numpy as np

X = np.array([0, 3, 10, 12, 24])  # variável independente
Y = np.array([0, 8, 12, 9, 0])  # variável dependente
n = np.size(X) - 1  # quantidade de subintervalos

A = 0

for i in range(0, n, 1):
    h = X[i + 1] - X[i]
    A_sub = (h / 2.0) * (Y[i] + Y[i + 1])
    A += A_sub


print("Estimativa da área da superfície do rio: %.2f m^2" % (A))
