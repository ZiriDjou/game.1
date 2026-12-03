from models.monster import Monster


class Tickler(Monster):
    """A fast, fragile fragment of stolen time that drops one Lost Minute."""

    def __init__(self, x):
        super().__init__(x)
        self.speed = 4
        self.health = 2
        
        
        self.kind = "tickler"     


class Borrower(Monster):
    """A slower, tougher hoarder of time that drops three Lost Minutes."""

    def __init__(self, x):
        super().__init__(x)
        self.speed = 2
        self.health = 6
        
        self.minutes_reward = 3
        
        self.kind = "borrower"