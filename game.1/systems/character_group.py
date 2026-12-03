class CharacterGroup:
    def __init__(self):
        self.members = []

    def add(self, character):
        self.members.append(character)

    def update(self, *args):
        for character in self.members:
            character.update(*args)
    def remove_dead(self):
        self.members = [c for c in self.members if c.is_alive()]

    def draw(self, screen, camera, view):
        for character in self.members:
            view.draw(screen, camera, character)