"""Подача мяча и отскоки от стенок, кирпичей и платформы."""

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

    def step(self, paddle, wall=None):
        """Сделать шаг и вернуть True, если мяч отскочил от платформы."""
        # Проверяем оси по очереди: сторона удара задаёт направление отскока.
        old_x = self.rect.x
        self.rect.x += self.dx
        if self.rect.left < LEFT:
            self.rect.left = LEFT
            self.dx = abs(self.dx)
        elif self.rect.right > RIGHT:
            self.rect.right = RIGHT
            self.dx = -abs(self.dx)
        elif wall is not None and wall.hit(self.rect):
            self.rect.x = old_x
            self.dx = -self.dx

        previous_bottom = self.rect.bottom
        self.rect.y += self.dy
        if self.rect.top < TOP:
            self.rect.top = TOP
            self.dy = abs(self.dy)
        elif wall is not None and wall.hit(self.rect):
            self.rect.bottom = previous_bottom
            self.dy = -self.dy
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
            return True
        return False

    def missed(self):
        """Проверить, ушёл ли весь мяч за нижнюю линию поля."""
        return self.rect.top >= FLOOR

    def draw(self, surface):
        """Нарисовать мяч на игровом поле."""
        pygame.draw.rect(surface, CORAL, self.rect)
