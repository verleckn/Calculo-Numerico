def f(x):
    y = -2 * x**4 + 12 * x - 11.3906
    return y


x_best = 1.14471424304867
tol = 0.01

x0 = 0
x1 = 1
x2 = 2
fx0 = f(x0)
fx1 = f(x1)
fx2 = f(x2)

erro_abs = float("inf")
i = 1

while erro_abs >= tol:
    print("i = %i" % (i))

    num_xq = (
        fx0 * (x1**2 - x2**2) + fx1 * (x2**2 - x0**2) + fx2 * (x0**2 - x1**2)
    )
    den_xq = 2 * (fx0 * (x1 - x2) + fx1 * (x2 - x0) + fx2 * (x0 - x1))
    xq = num_xq / den_xq
    fxq = f(xq)

    if xq < x1:
        if fxq < fx1:
            x0 = xq
            fx0 = fxq
        else:
            x2 = x1
            fx2 = fx1
            x1 = xq
            fx1 = fxq
    else:
        if fxq < fx1:
            x2 = xq
            fx2 = fxq
        else:
            x0 = x1
            fx0 = fx1
            x1 = xq
            fx1 = fxq

    erro_abs = abs(xq - x_best)

    print("x = %.14f" % (xq))
    print("erro_abs = %.14f" % (erro_abs))
    print()

    i += 1


print("x = %.14f" % (xq))
