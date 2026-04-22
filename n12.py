class A:
    def __str__(self):
        return 'A__str__method'
    def hello(self):
        print('Hello')

class B:
    def __str__(self):
        return 'B__str__method'
    def good_evening(self):
        print('Good evening')

class C(A, B):
    pass

class D(B, A):
    pass

if __name__ == "__main__":
    c = C()
    d = D()
    c.hello()
    c.good_evening()
    d.hello()
    d.good_evening()
    print(c)
    print(d)