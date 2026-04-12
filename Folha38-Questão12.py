import math


def f(x):
    y = math.sin(x) / x
    return y


a = 0  # limite inferior
b = 3  # limite superior
n = 13  # quantidade de pontos

h = (b - a) / (n - 1)  # tamanho de um subintervalo

fxa = 1
fxb = f(b)
soma = fxa + fxb

for i in range(1, n - 1, 1):
    xi = a + i * h
    fxi = f(xi)

    if i % 2 == 0:
        soma += 2 * fxi
    else:
        soma += 4 * fxi

I = (h / 3) * soma

print("Estimativa da integral: %.6f" % (I))
