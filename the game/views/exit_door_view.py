import pygame


class ExitDoorView:
    def __init__(self):
        self.prompt_font = pygame.font.Font(None, 26)

    def draw(self, screen, camera, door, player_rect, minutes, required_minutes):
        rect = camera.apply(door.rect)
        frame = rect.inflate(12, 10)

        if door.unlocked:
            frame_color = (230, 190, 90)
            body_color = (74, 54, 74)
            detail_color = (255, 225, 145)
        else:
            frame_color = (105, 88, 132)
            body_color = (35, 29, 55)
            detail_color = (145, 130, 170)

        pygame.draw.rect(screen, frame_color, frame, border_radius=18)
        pygame.draw.rect(screen, body_color, rect, border_radius=15)
        pygame.draw.rect(screen, detail_color, rect, 2, border_radius=15)
        pygame.draw.line(
            screen,
            detail_color,
            (rect.centerx, rect.top + 16),
            (rect.centerx, rect.bottom - 8),
            2,
        )

        if door.unlocked:
            pygame.draw.circle(screen, detail_color, (rect.centerx + 12, rect.centery), 4)
            pygame.draw.line(
                screen,
                (255, 235, 180),
                (rect.left + 12, rect.top + 18),
                (rect.left + 12, rect.bottom - 18),
                2,
            )
        else:
            lock_center = (rect.centerx, rect.centery)
            pygame.draw.arc(
                screen,
                detail_color,
                (lock_center[0] - 8, lock_center[1] - 10, 16, 18),
                0,
                3.14159,
                2,
            )
            lock_body = pygame.Rect(lock_center[0] - 10, lock_center[1] - 2, 20, 17)
            pygame.draw.rect(screen, detail_color, lock_body, border_radius=3)
            pygame.draw.circle(screen, body_color, lock_center, 2)

        if door.is_near(player_rect):
            if door.unlocked:
                message = "PRESS E TO ENTER"
                color = (255, 235, 170)
            else:
                remaining = max(0, required_minutes - minutes)
                message = "LOCKED - NEED " + str(remaining) + " MORE"
                color = (220, 210, 230)

            label = self.prompt_font.render(message, True, color)
            screen.blit(label, label.get_rect(midbottom=(rect.centerx, rect.top - 10)))
