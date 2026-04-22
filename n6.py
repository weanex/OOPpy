
class SparseArray:
    def __init__(self):
        self.data = {}
    
    def __setitem__(self, k, v):
        if v != 0:
            self.data[k] = v
        elif k in self.data:
            del self.data[k]
    
    def __getitem__(self, k):
        return self.data.get(k, 0)

if __name__ == "__main__":
    arr = SparseArray()
    arr[1] = 10
    arr[8] = 20
    for i in range(10):
        print(f"arr[{i}] = {arr[i]}")