def f(x):
    y = 25 + 0.01 * x
    return y


a = 300  # limite inferior
b = 600  # limite superior
n = 1000  # quantidade de subintervalos

h = (b - a) / n  # tamanho de um subintervalo

fxa = f(a)
fxb = f(b)
soma = fxa + fxb

for i in range(1, n, 1):
    xi = a + i * h
    fxi = f(xi)
    soma += 2 * fxi

I = (h / 2) * soma

print("Estimativa da integral: %.6f" % (I))
