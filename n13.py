
import math

class Weapon:
    def __init__(self, name, damage, range_):
        self.name, self.damage, self.range = name, damage, range_
    
    def hit(self, actor, target):
        if not target.is_alive():
            print("Враг уже повержен")
            return
        dist = math.hypot(actor.pos_x - target.pos_x, actor.pos_y - target.pos_y)
        if dist > self.range:
            print(f"Враг слишком далеко для оружия '{self.name}'")
        else:
            print(f"Враг нанесен урон оружием '{self.name}' в размере {self.damage}")
            target.get_damage(self.damage)
    
    def __str__(self):
        return self.name

class BaseCharacter:
    def __init__(self, x, y, hp):
        self.pos_x, self.pos_y, self.hp = x, y, hp
    
    def move(self, dx, dy):
        self.pos_x += dx
        self.pos_y += dy
    
    def is_alive(self):
        return self.hp > 0
    
    def get_damage(self, amount):
        self.hp = max(0, self.hp - amount)
    
    def get_coords(self):
        return (self.pos_x, self.pos_y)

class BaseEnemy(BaseCharacter):
    def __init__(self, x, y, weapon, hp):
        super().__init__(x, y, hp)
        self.weapon = weapon
    
    def hit(self, target):
        if isinstance(target, MainHero):
            self.weapon.hit(self, target)
        else:
            print("Могу ударить только Главного героя")
    
    def __str__(self):
        return f"Враг на позиции ({self.pos_x}, {self.pos_y}) с оружием '{self.weapon}'"

class MainHero(BaseCharacter):
    def __init__(self, x, y, name, hp):
        super().__init__(x, y, hp)
        self.name, self.weapons, self.cur = name, [], -1
        self.max_hp = 200
    
    def hit(self, target):
        if self.cur == -1:
            print("Я безоружен")
        elif isinstance(target, BaseEnemy):
            self.weapons[self.cur].hit(self, target)
        else:
            print("Могу ударить только Врага")
    
    def add_weapon(self, w):
        if isinstance(w, Weapon):
            self.weapons.append(w)
            if len(self.weapons) == 1:
                self.cur = 0
            print(f"Подобрал '{w}'")
        else:
            print("Это не оружие")
    
    def next_weapon(self):
        if self.cur == -1:
            print("Я безоружен")
        elif len(self.weapons) == 1:
            print("У меня только одно оружие")
        else:
            self.cur = (self.cur + 1) % len(self.weapons)
            print(f"Сменил оружие на '{self.weapons[self.cur]}'")
    
    def heal(self, amount):
        self.hp = min(self.hp + amount, self.max_hp)
        print(f"Попечился, теперь здоровья {self.hp}")

if __name__ == "__main__":
    sword = Weapon("Меч", 25, 2)
    bow = Weapon("Лук", 15, 10)
    hero = MainHero(0, 0, "Герой", 100)
    enemy = BaseEnemy(3, 0, sword, 50)
    
    hero.hit(enemy)
    hero.add_weapon(sword)
    hero.hit(enemy)
    hero.next_weapon()
    hero.add_weapon(bow)
    hero.next_weapon()
    hero.heal(30)
    print(enemy)