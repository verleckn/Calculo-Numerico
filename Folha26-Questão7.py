import math


def f(x):
    y = 30 - (math.pi / 6) * x**2 * (9 - x)
    return y


xa = 2
xb = 5
tol = 1 * 10**-8
xr_old = xb

fxa = f(xa)
fxb = f(xb)

erro_abs = float("inf")
i = 1

while erro_abs > tol:
    xr = xb - fxb * ((xa - xb) / (fxa - fxb))
    fxr = f(xr)

    print("\n")
    print("Iteração: %i" % (i))
    print("xr = %.14f" % (xr))

    if fxa * fxr < 0:
        xb = xr
        fxb = fxr
    else:
        xa = xr
        fxa = fxr

    erro_abs = abs(xr - xr_old)
    xr_old = xr
    i += 1

print("\n")
print("\n")
print("Logo, a profundidade h da água será aproximadamente %.2f m." % (xr))
