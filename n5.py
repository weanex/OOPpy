
class ReversedList:
    def __init__(self, lst):
        self.lst = lst
    
    def __len__(self):
        return len(self.lst)
    
    def __getitem__(self, i):
        return self.lst[-i-1]

if __name__ == "__main__":
    r = ReversedList([10,20,30])
    for i in range(len(r)):
        print(r[i])
    print(len(ReversedList([1])))
    r2 = ReversedList([10])
    print(len(r2))
    print(r2[0])