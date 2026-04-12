import numpy as np

A = np.array([[10, -2, -1], [-2, 9, -3], [-1, -3, 12]])
B = np.array([7, -8, 15])

n = np.size(B)  # quantidade de equações

k = 0
X = np.zeros(n)

print("iteração k = %i [ %8.5f %8.5f %8.5f ]" % (k, *X))

for k in range(1, 4, 1):
    for i in range(0, n, 1):
        soma = 0
        for j in range(0, n, 1):
            if j != i:
                soma += A[i, j] * X[j]

        X[i] = (1 / A[i, i]) * (B[i] - soma)

    print("iteração k = %i [ %8.5f %8.5f %8.5f ]" % (k, *X))
