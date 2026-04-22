
class Queue:
    def __init__(self, *args):
        self.items = list(args)
    
    def append(self, *vals):
        self.items.extend(vals)
    
    def copy(self):
        q = Queue()
        q.items = self.items.copy()
        return q
    
    def pop(self):
        return self.items.pop(0) if self.items else None
    
    def extend(self, q):
        self.items.extend(q.items)
    
    def next(self):
        return Queue(*self.items[1:]) if len(self.items) > 1 else Queue()
    
    def __add__(self, other):
        q = self.copy()
        q.extend(other)
        return q
    
    def __iadd__(self, other):
        self.extend(other)
        return self
    
    def __eq__(self, other):
        return self.items == other.items
    
    def __rshift__(self, n):
        return Queue(*self.items[n:]) if n < len(self.items) else Queue()
    
    def __str__(self):
        if not self.items:
            return "[]"
        return "[" + " -> ".join(str(i) for i in self.items) + "]"
    
    def __next__(self):
        return self.next()

if __name__ == "__main__":
    q1 = Queue(1,2,3)
    print(q1)
    q1.append(4,5)
    print(q1)
    q2 = q1.copy()
    print(q2)
    print(q1 == q2)
    print(q1.pop())
    print(q1)
    q3 = q1.next()
    print(q3)
    print(q1 + q3)