# 
class Rational:
    def __init__(self, a=0, b=1):
        self.a, self.b = a, b
        self._normalize()
    
    def _normalize(self):
        from math import gcd
        g = gcd(self.a, self.b)
        self.a //= g
        self.b //= g
        if self.b < 0:
            self.a = -self.a
            self.b = -self.b
    
    def numerator(self):
        return self.a
    
    def denominator(self):
        return self.b
    
    def __float__(self):
        return self.a / self.b
    
    def __str__(self):
        return f"{self.a}/{self.b}" if self.b != 1 else str(self.a)
    
    def __add__(self, other):
        return Rational(self.a * other.b + other.a * self.b, self.b * other.b)
    
    def __sub__(self, other):
        return Rational(self.a * other.b - other.a * self.b, self.b * other.b)
    
    def __mul__(self, other):
        return Rational(self.a * other.a, self.b * other.b)
    
    def __truediv__(self, other):
        return Rational(self.a * other.b, self.b * other.a)
    
    def __eq__(self, other):
        return self.a == other.a and self.b == other.b
    
    def __ne__(self, other):
        return not self.__eq__(other)
    
    def __lt__(self, other):
        return self.a * other.b < other.a * self.b
    
    def __le__(self, other):
        return self.a * other.b <= other.a * self.b
    
    def __gt__(self, other):
        return self.a * other.b > other.a * self.b
    
    def __ge__(self, other):
        return self.a * other.b >= other.a * self.b

if __name__ == "__main__":
    r1 = Rational(1,2)
    r2 = Rational(1,3)
    print(r1, r2)
    print(r1 + r2)
    print(r1 - r2)
    print(r1 * r2)
    print(r1 / r2)
    print(float(r1))
    print(r1 > r2)