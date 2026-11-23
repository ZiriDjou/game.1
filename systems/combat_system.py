from settings import ATTACK_DAMAGE, CONTACT_DAMAGE

class CombatSystem:
    def player_attacks(self, hero, monsters):
        attack_box = hero.attack()
        for monster in monsters.members:
            if monster.is_alive() and attack_box.colliderect(monster.rect):
                monster.take_hit(ATTACK_DAMAGE, hero.facing)
                
                if not monster.is_alive():
                    hero.add_score(monster.points)
                    

    def monsters_touch_player(self, hero, monsters):
        for monster in monsters.members:
            if hero.rect.colliderect(monster.rect):
                if hero.rect.centerx < monster.rect.centerx:
                    push = -1
                else:
                    push = 1
                hero.get_hurt(CONTACT_DAMAGE, push)