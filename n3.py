
class Selector:
    def __init__(self, nums):
        self.nums = nums
    
    def get_odds(self):
        return [n for n in self.nums if n % 2]
    
    def get_evens(self):
        return [n for n in self.nums if n % 2 == 0]

if __name__ == "__main__":
    sel = Selector([1,2,3,4,5,6,7,8,9,10])
    print(sel.get_odds())
    print(sel.get_evens())