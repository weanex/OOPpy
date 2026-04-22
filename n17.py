
class Talk:
    def __init__(self, topic, start, duration):
        self.topic = topic
        self.start = start
        self.duration = duration
        self.end = start + duration

class Conference:
    def __init__(self, name):
        self.name = name
        self.talks = []
    
    def add_talk(self, topic, start, duration):
        new = Talk(topic, start, duration)
        for t in self.talks:
            if not (new.end <= t.start or new.start >= t.end):
                print(f"Ошибка: {topic} пересекается с {t.topic}")
                return False
        self.talks.append(new)
        self.talks.sort(key=lambda x: x.start)
        print(f"Добавлен: {topic}")
        return True
    
    def total_time(self):
        return sum(t.duration for t in self.talks)
    
    def longest_break(self):
        if len(self.talks) < 2:
            return 0
        return max(self.talks[i].start - self.talks[i-1].end for i in range(1, len(self.talks)))
    
    def show(self):
        print(f"\n=== {self.name} ===")
        for t in self.talks:
            h, m = t.start // 60, t.start % 60
            print(f"  {h:02d}:{m:02d} - {t.topic} ({t.duration} мин)")
        print(f"Общая длительность: {self.total_time()} мин")
        print(f"Самый длинный перерыв: {self.longest_break()} мин")

if __name__ == "__main__":
    conf = Conference("PyCon 2024")
    conf.add_talk("Вступление", 9*60, 30)
    conf.add_talk("Python Basics", 10*60, 60)
    conf.add_talk("Обед", 12*60, 60)
    conf.add_talk("Advanced OOP", 14*60, 45)
    conf.show()