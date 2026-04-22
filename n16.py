
from math import sqrt

class Function:
    def __init__(self, expr, name=None):
        self.expr = expr
        self.name = name
    
    def __call__(self, x):
        return self.expr(x)
    
    def __add__(self, other):
        return Function(lambda x: self(x) + other(x))
    
    def __sub__(self, other):
        return Function(lambda x: self(x) - other(x))
    
    def __mul__(self, other):
        return Function(lambda x: self(x) * other(x))
    
    def __truediv__(self, other):
        return Function(lambda x: self(x) / other(x))

def x_func(x):
    return x

def sqrt_func(x):
    return sqrt(x)

functions = {"x": Function(x_func, "x"), "sqrt_fun": Function(sqrt_func, "sqrt_fun")}

def process_commands():
    n = int(input())
    for _ in range(n):
        cmd = input().split()
        if cmd[0] == "define":
            name, a, op, b = cmd[1], cmd[2], cmd[3], cmd[4]
            f1, f2 = functions[a], functions[b]
            if op == "+":
                functions[name] = f1 + f2
            elif op == "-":
                functions[name] = f1 - f2
            elif op == "*":
                functions[name] = f1 * f2
            elif op == "/":
                functions[name] = f1 / f2
        elif cmd[0] == "calculate":
            name = cmd[1]
            points = list(map(int, cmd[2:]))
            f = functions[name]
            print(" ".join(str(f(p)) for p in points))

if __name__ == "__main__":
    process_commands()