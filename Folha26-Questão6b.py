def f(x):
    y = 1 - (400 / 9.81) * ((3 + x) / (3 * x + (x**2) / 2) ** 3)
    return y


xa = 0.5
xb = 2.5
tol = 1 * 10**-8

fxa = f(xa)
fxb = f(xb)

inter = abs(xa - xb)
i = 1

while inter > tol:
    xc = (xa + xb) / 2
    fxc = f(xc)

    print("\n")
    print("Iteração: %i" % (i))
    print("xc = %.14f" % (xc))

    if fxa * fxc < 0:
        xb = xc
        fxb = fxc
    else:
        xa = xc
        fxa = fxc

    inter = abs(xa - xb)
    i += 1

print("\n")
print("\n")
print(
    "Logo, a profundidade crítica y do canal será aproximadamente %.2f m."
    % (xc)
)
