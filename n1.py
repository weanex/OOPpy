class BigBell:
    def __init__(self):
        self.next_ding = True
    
    def sound(self):
        if self.next_ding:
            print("ding")
        else:
            print("dong")
        self.next_ding = not self.next_ding


if __name__ == "__main__":
    bell = BigBell()
    bell.sound()  
    bell.sound()  
    bell.sound()  