import math


def f(x):
    y = math.sin(x**2)
    return y


a = 0  # limite inferior
b = 2  # limite superior
n = 99  # quantidade de pontos

h = (b - a) / (n - 1)  # tamanho de um subintervalo

fxa = f(a)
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
