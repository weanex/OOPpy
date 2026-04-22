
class Fraction:
    def __init__(self, num, den=1):
        self.num, self.den = num, den
        self._normalize()
    
    def _normalize(self):
        from math import gcd
        g = gcd(self.num, self.den)
        self.num //= g
        self.den //= g
        if self.den < 0:
            self.num = -self.num
            self.den = -self.den
    
    def __add__(self, other):
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)
    
    def __sub__(self, other):
        return Fraction(self.num * other.den - other.num * self.den, self.den * other.den)
    
    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den)
    
    def __truediv__(self, other):
        return Fraction(self.num * other.den, self.den * other.num)
    
    def __str__(self):
        return f"{self.num}/{self.den}" if self.den != 1 else str(self.num)

if __name__ == "__main__":
    f1, f2 = Fraction(1,2), Fraction(1,3)
    print(f"{f1} + {f2} = {f1 + f2}")
    print(f"{f1} - {f2} = {f1 - f2}")
    print(f"{f1} * {f2} = {f1 * f2}")
    print(f"{f1} / {f2} = {f1 / f2}")