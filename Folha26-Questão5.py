import math


def f(x):
    y = 35 - (9.8 / 15) * x * (1 - math.e ** (-135 / x))
    return y


xa = 50
xb = 100


fxa = f(xa)
fxb = f(xb)


for i in range(1, 10 + 1, 1):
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

print("\n")
print("\n")
print("Logo, a massa m do paraquedista será aproximadamente %.2f kg." % (xr))
