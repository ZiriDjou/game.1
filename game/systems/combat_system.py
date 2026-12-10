from settings import CONTACT_DAMAGE

class CombatSystem:
    def bullets_hit_monsters(self, projectiles, monsters, rewards):
        for bullet in projectiles.members:
            for monster in monsters.members:
                if bullet.is_alive() and monster.is_alive() and bullet.rect.colliderect(monster.rect):
                    monster.take_hit(bullet.damage, bullet.direction)
                    bullet.destroy()
                    if not monster.is_alive():
                        rewards.add(monster.drop_reward())

    def bullets_hit_obstacles(self, projectiles, solids):
        for bullet in projectiles.members:
            for solid in solids:
                if bullet.rect.colliderect(solid):
                    bullet.destroy()
                    break

    def hero_collects_rewards(self, hero, rewards):
        for reward in rewards.members:
            if reward.is_alive() and hero.rect.colliderect(reward.rect):
                hero.add_minutes(reward.value)
                reward.collect()
    def monsters_touch_player(self, hero, monsters):
        for monster in monsters.members:
            if hero.rect.colliderect(monster.rect):
                if hero.rect.centerx < monster.rect.centerx:
                    push = -1
                else:
                    push = 1
                hero.get_hurt(CONTACT_DAMAGE, push)