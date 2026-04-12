import math


def f(x):
    y = -2 * x**4 + 12 * x - 11.3906
    return y


R = (math.sqrt(5) - 1) / 2

op = "max"

xi = 0
xf = 2
x_best = 1.14471424304867
tol = 0.0002

erro_abs = float("inf")
i = 1

d = R * (xf - xi)

x1 = xi + d
x2 = xf - d
fx1 = f(x1)
fx2 = f(x2)

while erro_abs >= tol:
    print("i = %i" % (i))

    if op == "min":
        if fx1 > fx2:
            x = x2
            xf = x1
            x1 = x2
            fx1 = fx2
            d = R * (xf - xi)
            x2 = xf - d
            fx2 = f(x2)
        else:
            x = x1
            xi = x2
            x2 = x1
            fx2 = fx1
            d = R * (xf - xi)
            x1 = xi + d
            fx1 = f(x1)
    elif op == "max":
        if fx1 > fx2:
            x = x1
            xi = x2
            x2 = x1
            fx2 = fx1
            d = R * (xf - xi)
            x1 = xi + d
            fx1 = f(x1)
        else:
            x = x2
            xf = x1
            x1 = x2
            fx1 = fx2
            d = R * (xf - xi)
            x2 = xf - d
            fx2 = f(x2)
    else:
        break

    erro_abs = abs(x - x_best)

    print("x = %.14f" % (x))
    print("erro_abs = %.14f" % (erro_abs))
    print()

    i += 1

print("x = %.14f" % (x))
