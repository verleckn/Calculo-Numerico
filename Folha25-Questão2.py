def f(x):
    y = x**6 - 2 * x**2 + 4 * x - 8
    return y


xa = 1
xb = 2
x_best = 1.357407055077686
tol = 1 * 10**-4

fxa = f(xa)
fxb = f(xb)

erro_rel = float('inf')
i = 1

while erro_rel > tol:
    xr = xb - fxb * ((xa - xb) / (fxa - fxb))
    fxr = f(xr)

    erro_rel = abs((x_best - xr) / x_best)

    print("\n")
    print("Iteração: %i" % (i))
    print("Erro relativo: %.14f" % (erro_rel))
    print(("xr = %.14f" % (xr)))

    if fxa * fxr < 0:
        xb = xr
        fxb = fxr
    else:
        xa = xr
        fxa = fxr

    i += 1
