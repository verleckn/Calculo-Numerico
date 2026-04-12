import numpy as np

# n = int(input("Informe o valor de n: "))
n = 3
np.random.seed(10)


F = np.random.rand(n, n)
G = np.random.rand(n, n)

QD = 0

for i in range(0, n, 1):
    for j in range(0, n, 1):
        QD += (F[i, j] - G[i, j]) ** 2

EMQ = QD / (n**2)

print("Erro Médio Quadrático (EMQ): %.9f" % (EMQ))
