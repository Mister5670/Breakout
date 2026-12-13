"""Запуск игры с платформой и мячом."""

import pygame

from game.ball import Ball
from game.field import SIZE, WINDOW, Paddle, direction_from_keys, draw_field


def main():
    """Запускать мяч пробелом и готовить новую подачу после промаха."""
    pygame.init()
    window = pygame.display.set_mode(WINDOW)
    pygame.display.set_caption("Призма-отбой | Пробел — подача")
    field = pygame.Surface(SIZE)
    clock = pygame.time.Clock()
    paddle = Paddle()
    ball = Ball(paddle)
    flying = False
    running = True
    steps = 0.0
    while running:
        seconds = min(clock.tick(60) / 1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                flying = True
        paddle.move(direction_from_keys(pygame.key.get_pressed()), seconds)
        if not flying:
            ball.serve(paddle)
        steps += seconds * 60
        while steps >= 1:
            if flying:
                ball.step(paddle)
                if ball.missed():
                    flying = False
                    ball.serve(paddle)
            steps -= 1
        draw_field(field)
        paddle.draw(field)
        ball.draw(field)
        pygame.transform.scale(field, WINDOW, window)
        pygame.display.flip()
    pygame.quit()


if __name__ == '__main__':
    main()
