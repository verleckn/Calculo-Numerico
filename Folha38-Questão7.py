def f(x):
    y = x ** (1 / 2)
    return y


a = 0  # limite inferior
b = 4  # limite superior
n = 15  # quantidade de pontos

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

print("Estimativa da área: %.6f" % (I))

I_anal = (2 / 3) * (b ** (1.5)) - (2 / 3) * (a ** (1.5))

erro_abs = abs(I_anal - I)
erro_rel = erro_abs / I_anal

print("Área analítica: %.6f" % (I_anal))
print("Erro absoluto: %.6f" % (erro_abs))
print("Erro relativo: %.6f (ou %.2f%%)" % (erro_rel, erro_rel * 100))
