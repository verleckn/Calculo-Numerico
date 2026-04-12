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

print("Média da Matriz F: %.9f" % (media_F))
print("Média da Matriz G: %.9f" % (media_G))
