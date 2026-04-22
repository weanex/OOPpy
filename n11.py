class Summator:
    def transform(self, n):
        return n
    
    def sum(self, N):
        return sum(self.transform(i) for i in range(1, N+1))

class PowerSummator(Summator):
    def __init__(self, b):
        self.b = b
    
    def transform(self, n):
        return n ** self.b

class SquareSummator(PowerSummator):
    def __init__(self):
        super().__init__(2)

class CubeSummator(PowerSummator):
    def __init__(self):
        super().__init__(3)

if __name__ == "__main__":
    N = 5
    ps = PowerSummator(4)
    print(f"Сумма 4-х степеней 1..{N}: {ps.sum(N)}")
    print(f"Сумма квадратов: {SquareSummator().sum(N)}")
    print(f"Сумма кубов: {CubeSummator().sum(N)}")