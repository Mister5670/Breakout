"""Состояние одной партии от подачи до победы или поражения."""

from game.ball import Ball
from game.bricks import Wall
from game.display import draw_number
from game.field import FRAME, SIZE, Paddle, draw_field


class Session:
    """Связывает платформу, мяч, стену и оставшиеся попытки."""

    def __init__(self, lives, difficulty):
        self.paddle = Paddle()
        self.ball = Ball(self.paddle)
        self.wall = Wall()
        self.lives = lives
        self.serves = 0
        self.difficulty = difficulty
        self.state = "ready"

    def move(self, direction, seconds):
        """Переместить платформу, а перед подачей — и лежащий на ней мяч."""
        if self.state in ("ready", "playing"):
            self.paddle.move(direction, seconds)
            if self.state == "ready":
                self.ball.serve(self.paddle)

    def launch(self):
        """Пробел начинает розыгрыш только во время ожидания подачи."""
        if self.state == "ready":
            self.state = "playing"
            self.serves += 1

    def step(self):
        """Сделать шаг физики. Вернуть True один раз, когда партия закончилась."""
        if self.state != "playing":
            return False
        hit_paddle = self.ball.step(self.paddle, self.wall)
        if hit_paddle and self.difficulty == "hard":
            self.wall.shift_rows()
        if not self.wall.bricks:
            self.state = "won"
            return True
        if self.ball.missed():
            self.lives -= 1
            if self.lives == 0:
                self.state = "lost"
                return True
            self.state = "ready"
            self.ball.serve(self.paddle)
        return False

    def draw(self, surface, font):
        """Нарисовать кадр, три числа и подсказку для текущего состояния."""
        draw_field(surface)
        self.wall.draw(surface)
        self.paddle.draw(surface)
        draw_number(surface, f"{self.wall.score:03}", 112)
        draw_number(surface, str(self.lives), 240)
        draw_number(surface, "2" if self.difficulty == "hard" else "1", 312)
        if self.state in ("ready", "playing"):
            self.ball.draw(surface)
        messages = {
            "ready": "ПРОБЕЛ  ·  ПОДАЧА",
            "won": "ПОБЕДА!   R  ·  НОВАЯ ПАРТИЯ",
            "lost": "МЯЧ УПУЩЕН   R  ·  НОВАЯ ПАРТИЯ",
        }
        if self.state in messages:
            label = font.render(messages[self.state], True, FRAME)
            surface.blit(label, label.get_rect(center=(SIZE[0] // 2, 157)))
