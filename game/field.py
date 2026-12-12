"""Размеры поля, палитра, рамка и управляемая платформа."""

import pygame

SIZE = (400, 220)
WINDOW = (800, 440)
LEFT, RIGHT, TOP = 56, 344, 34
FLOOR = 218
FRAME = (193, 184, 184)
CORAL = (245, 65, 85)
MINT = (82, 220, 161)


class Paddle:
    """Платформа перемещается только вдоль нижнего края поля."""

    def __init__(self):
        self.rect = pygame.Rect(RIGHT - 28, 210, 28, 4)
        self.x = float(self.rect.x)

    def move(self, direction, seconds):
        """Сдвинуть платформу по направлению −1, 0 или 1 за данное время."""
        self.x += direction * 185 * seconds
        self.x = max(LEFT, min(self.x, RIGHT - self.rect.width))
        self.rect.x = round(self.x)

    def draw(self, surface):
        """Нарисовать коралловую платформу с короткой светлой меткой по центру."""
        pygame.draw.rect(surface, CORAL, self.rect)
        x = self.rect.centerx
        pygame.draw.line(surface, (255, 174, 168), (x - 2, self.rect.y), (x + 2, self.rect.y))


def direction_from_keys(keys):
    """Получить горизонтальное направление по стрелкам или A и D."""
    left = keys[pygame.K_LEFT] or keys[pygame.K_a]
    right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
    return int(right) - int(left)


def draw_field(surface):
    """Очистить поле и нарисовать три стенки с цветными нижними краями."""
    surface.fill((0, 0, 0))
    pygame.draw.rect(surface, FRAME, (LEFT - 16, 17, RIGHT - LEFT + 32, TOP - 17))
    for x, tip_color in [(LEFT - 16, MINT), (RIGHT, CORAL)]:
        pygame.draw.rect(surface, FRAME, (x, TOP, 16, 210 - TOP))
        pygame.draw.rect(surface, tip_color, (x, 210, 16, FLOOR - 210))
