import numpy as np

# n = int(input("Informe o valor de n: "))
n = 3
np.random.seed(10)


F = np.random.rand(n, n)
G = np.random.rand(n, n)


somaF = 0
somaG = 0

for i in range(0, n, 1):
    for j in range(0, n, 1):
        somaF += F[i, j]
        somaG += G[i, j]

media_F = somaF / (n**2)
media_G = somaG / (n**2)

DaF = 0
DaG = 0

for i in range(0, n, 1):
    for j in range(0, n, 1):
        DaF += abs(F[i, j] - media_F)
        DaG += abs(G[i, j] - media_G)


dam_F = DaF / (n**2)
dam_G = DaG / (n**2)

print("Desvio Absoluto Medio de F (DAM): %.9f" % (dam_F))
print("Desvio Absoluto Medio de G (DAM): %.9f" % (dam_G))
