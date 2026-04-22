
class Balance:
    def __init__(self):
        self.left = 0
        self.right = 0
    
    def add_right(self, w):
        self.right += w
    
    def add_left(self, w):
        self.left += w
    
    def result(self):
        if self.left == self.right:
            return "="
        return "L" if self.left > self.right else "R"

if __name__ == "__main__":
    balance = Balance()
    balance.add_right(18)
    balance.add_left(5)
    balance.add_left(2)
    print(balance.result())
    balance.add_left(1)
    print(balance.result())