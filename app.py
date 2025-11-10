class SuperHero:
    def __init__(self, name, age):
        self.name = name
        self.age = age 
    def __str__(self):
        return self.name 
    def is_Elder(self, other_hero) -> bool:
        return self.age > other_hero.age
    


