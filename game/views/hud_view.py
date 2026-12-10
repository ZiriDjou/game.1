import pygame


class HUDView:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.heart_full = self.make_heart(34, (210, 50, 80), True)
        self.heart_empty = self.make_heart(34, (65, 45, 70), False)

    def make_heart(self, size, color, shine):
        big = size * 4  # draw it big then shrink = smooth edges
        surf = pygame.Surface((big, big), pygame.SRCALPHA)
        r = int(big * 0.22)
        pygame.draw.circle(surf, color, (int(big * 0.3), int(big * 0.35)), r)
        pygame.draw.circle(surf, color, (int(big * 0.7), int(big * 0.35)), r)
        pygame.draw.polygon(surf, color, [
            (int(big * 0.09), int(big * 0.43)),
            (int(big * 0.91), int(big * 0.43)),
            (int(big * 0.5), int(big * 0.92)),
        ])
        if shine:
            pygame.draw.circle(surf, (255, 170, 185), (int(big * 0.28), int(big * 0.3)), int(big * 0.07))
        return pygame.transform.smoothscale(surf, (size, size))

    def draw(self, screen, player, required_minutes, ammo_observer=None, info_observer=None, theme_name=None):
        for i in range(player.max_health):
            heart = self.heart_full if i < player.health else self.heart_empty
            screen.blit(heart, (20 + i * 40, 20))

        minutes_text = self.font.render(
            "Lost Minutes: " + str(player.minutes) + " / " + str(required_minutes),
            True,
            (255, 235, 170),
        )
        screen.blit(minutes_text, (20, 64))

        # Top-right TP 6 Info Panel (Strategy + Observer + Facade telemetry)
        right_x = screen.get_width() - 290
        y = 20

        mode_label = self.small_font.render(
            f"Weapon [1-4/Q]: {player.shooting_strategy.name}",
            True,
            (220, 240, 255),
        )
        screen.blit(mode_label, (right_x, y))
        y += 24

        if ammo_observer is not None:
            if ammo_observer.reload_timer > 0:
                ammo_str = "Ammo [K]: RELOADING..."
                ammo_color = (255, 160, 120)
            else:
                ammo_str = f"Ammo [K]: {ammo_observer.ammo} / {ammo_observer.max_ammo}"
                ammo_color = (255, 235, 170) if ammo_observer.ammo > 5 else (255, 110, 110)
            ammo_label = self.small_font.render(ammo_str, True, ammo_color)
            screen.blit(ammo_label, (right_x, y))
            y += 24

        if theme_name is not None:
            theme_label = self.small_font.render(
                f"Theme [T]: {theme_name}",
                True,
                (190, 255, 220),
            )
            screen.blit(theme_label, (right_x, y))
            y += 24

        if info_observer is not None:
            shots_label = self.small_font.render(
                f"Shots Fired: {info_observer.total_shots}",
                True,
                (210, 210, 235),
            )
            screen.blit(shots_label, (right_x, y))
            y += 24
            if info_observer.status_message:
                msg_label = self.small_font.render(
                    info_observer.status_message,
                    True,
                    (255, 220, 140),
                )
                screen.blit(msg_label, (right_x, y))