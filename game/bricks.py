"""Шесть цветных рядов, разрушение кирпичей и циклический сдвиг стены."""

import pygame

from game.field import LEFT, RIGHT

COLORS = [
    (224, 76, 85), (239, 135, 56), (241, 183, 67),
    (224, 228, 75), (91, 221, 142), (84, 81, 231),
]
BRICK_WIDTH = 16
BRICK_HEIGHT = 7
WALL_TOP = 62


class Wall:
    """Кирпичная стена хранит прямоугольники, их цвета и счёт."""

    def __init__(self):
        self.bricks = []
        self.score = 0
        for row, color in enumerate(COLORS):
            y = WALL_TOP + row * BRICK_HEIGHT
            for x in range(LEFT, RIGHT, BRICK_WIDTH):
                rect = pygame.Rect(x, y, BRICK_WIDTH, BRICK_HEIGHT)
                self.bricks.append((rect, color))

    def hit(self, ball_rect):
        """Удалить первый задетый кирпич, дать очко и вернуть True при попадании."""
        for index, (rect, color) in enumerate(self.bricks):
            if ball_rect.colliderect(rect):
                self.bricks.pop(index)
                self.score += 1
                return True
        return False

    def shift_rows(self):
        """Сдвинуть ряды на один кирпич: верхний вправо, следующий влево и так далее."""
        field_width = RIGHT - LEFT
        for rect, color in self.bricks:
            row = (rect.top - WALL_TOP) // BRICK_HEIGHT
            step = BRICK_WIDTH if row % 2 == 0 else -BRICK_WIDTH
            # Остаток от деления переносит крайний кирпич на другой край ряда.
            rect.x = LEFT + (rect.x - LEFT + step) % field_width

    def draw(self, surface):
        """Нарисовать ряды с тонким швом у правого края кирпича."""
        for rect, color in self.bricks:
            pygame.draw.rect(surface, color, rect)
            seam = tuple(channel * 9 // 10 for channel in color)
            x = rect.right - 1
            pygame.draw.line(surface, seam, (x, rect.top), (x, rect.bottom - 1))
