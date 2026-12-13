"""Подача мяча и отскоки от границ и платформы."""

import pygame

from game.field import CORAL, FLOOR, LEFT, RIGHT, TOP


class Ball:
    """Квадратный мяч. Скорость задаётся смещением за один шаг физики."""

    def __init__(self, paddle):
        self.rect = pygame.Rect(0, 0, 4, 4)
        self.serve(paddle)

    def serve(self, paddle):
        """Поставить мяч над серединой платформы перед подачей."""
        self.rect.midbottom = (paddle.rect.centerx, paddle.rect.top - 1)
        self.dx = -1 if paddle.rect.centerx >= (LEFT + RIGHT) // 2 else 1
        self.dy = -2

    def step(self, paddle):
        """Продвинуть мяч на один короткий шаг."""
        self.rect.x += self.dx
        if self.rect.left < LEFT:
            self.rect.left = LEFT
            self.dx = abs(self.dx)
        elif self.rect.right > RIGHT:
            self.rect.right = RIGHT
            self.dx = -abs(self.dx)

        previous_bottom = self.rect.bottom
        self.rect.y += self.dy
        if self.rect.top < TOP:
            self.rect.top = TOP
            self.dy = abs(self.dy)
        elif self.dy > 0 and previous_bottom <= paddle.rect.top and self.rect.colliderect(paddle.rect):
            self.rect.bottom = paddle.rect.top
            self.dy = -abs(self.dy)
            # Края платформы посылают мяч вбок сильнее, чем середина.
            offset = self.rect.centerx - paddle.rect.centerx
            if offset < -5:
                self.dx = -2
            elif offset > 5:
                self.dx = 2
            else:
                self.dx = 1 if self.dx > 0 else -1

    def missed(self):
        """Проверить, ушёл ли весь мяч за нижнюю линию поля."""
        return self.rect.top >= FLOOR

    def draw(self, surface):
        """Нарисовать мяч на игровом поле."""
        pygame.draw.rect(surface, CORAL, self.rect)
