def f(x):
    y = x**3 + x - 1 
    return y

n = 3

x_ant = 4
x_atual = 1.5


fx_ant = f(x_ant)
fx_atual = f(x_atual)

for i in range(1, n + 1):
    x_post = x_atual - fx_atual*(x_ant - x_atual)/(fx_ant - fx_atual)
    
    print("\n")
    print("Iteração: %i" % (i))
    print("x = %.14f" % (x_post))
    
    x_ant = x_atual
    fx_ant = fx_atual
    
    x_atual = x_post
    fx_atual = f(x_post)
    
print("\n")
print("x = %.14f" % (x_post))