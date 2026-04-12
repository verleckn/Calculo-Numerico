import numpy as np

A = np.array([[12, -3, 2], [-3, 10, -1], [2, -1, 8]])
B = np.array([15, 27, -9])

n = np.size(B)  # quantidade de equações

k = 0
X = np.zeros(n)

print("iteração k = %i [ %8.5f %8.5f %8.5f ]" % (k, *X))

for k in range(1, 4, 1):
    X_temp = np.zeros(n)

    for i in range(0, n, 1):
        soma = 0
        for j in range(0, n, 1):
            if j != i:
                soma += A[i, j] * X[j]

        X_temp[i] = (1 / A[i, i]) * (B[i] - soma)

    X = X_temp

    print("iteração k = %i [ %8.5f %8.5f %8.5f ]" % (k, *X))
