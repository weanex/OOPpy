
class Summator:
    def transform(self, n):
        return n
    
    def sum(self, N):
        return sum(self.transform(i) for i in range(1, N+1))

class SquareSummator(Summator):
    def transform(self, n):
        return n ** 2

class CubeSummator(Summator):
    def transform(self, n):
        return n ** 3

if __name__ == "__main__":
    s = Summator()
    sq = SquareSummator()
    c = CubeSummator()
    N = 5
    print(f"Сумма 1..{N}: {s.sum(N)}")
    print(f"Сумма квадратов 1..{N}: {sq.sum(N)}")
    print(f"Сумма кубов 1..{N}: {c.sum(N)}")