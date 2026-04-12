import math


def simpson13(a, b, n):
    if n % 2 == 0:
        raise ValueError("Erro: O número de pontos 'n' deve ser ímpar.")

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

    return I


def f(x):
    y = math.sin(x)
    return y


a = 0  # limite inferior
b = math.pi  # limite superior
n = 10  # quantidade de pontos

I = simpson13(a, b, n)

print("Estimativa da integral: %.6f" % (I))
