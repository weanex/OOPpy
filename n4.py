
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __ne__(self, other):
        return not self.__eq__(other)

if __name__ == "__main__":
    p1, p2, p3 = Point(1,2), Point(1,2), Point(3,4)
    print(p1 == p2)
    print(p1 == p3)
    print(p1 != p3)