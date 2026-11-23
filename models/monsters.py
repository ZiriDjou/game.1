from models.monster import Monster


class Tickler(Monster):  # fast and weak
    def __init__(self, x):
        super().__init__(x)
        self.speed = 4
        self.health = 2
        
        
        self.kind = "tickler"     


class Borrower(Monster):  # slow and tough
    def __init__(self, x):
        super().__init__(x)
        self.speed = 2
        self.health = 6
        self.points = 30
        self.minutes_reward = 3
        
        self.kind = "borrower"