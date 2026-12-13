"""Запуск версии со стеной кирпичей и двумя уровнями сложности."""

import argparse

import pygame

from game.ball import Ball
from game.bricks import Wall
from game.display import draw_number
from game.field import SIZE, WINDOW, Paddle, direction_from_keys, draw_field


def main(difficulty="normal"):
    """Запускать мяч пробелом и готовить новую подачу после промаха."""
    pygame.init()
    window = pygame.display.set_mode(WINDOW)
    pygame.display.set_caption("Призма-отбой | Пробел — подача")
    field = pygame.Surface(SIZE)
    clock = pygame.time.Clock()
    paddle = Paddle()
    ball = Ball(paddle)
    wall = Wall()
    flying = False
    running = True
    steps = 0.0
    steps_per_second = 90 if difficulty == "hard" else 60
    while running:
        seconds = min(clock.tick(60) / 1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if not wall.bricks:
                    wall = Wall()
                    ball.serve(paddle)
                flying = True
        paddle.move(direction_from_keys(pygame.key.get_pressed()), seconds)
        if not flying:
            ball.serve(paddle)
        steps += seconds * steps_per_second
        while steps >= 1:
            if flying:
                hit_paddle = ball.step(paddle, wall)
                if hit_paddle and difficulty == "hard":
                    wall.shift_rows()
                if ball.missed() or not wall.bricks:
                    flying = False
                    ball.serve(paddle)
            steps -= 1
        draw_field(field)
        wall.draw(field)
        draw_number(field, f"{wall.score:03}", 112)
        draw_number(field, "2" if difficulty == "hard" else "1", 312)
        paddle.draw(field)
        ball.draw(field)
        pygame.transform.scale(field, WINDOW, window)
        pygame.display.flip()
    pygame.quit()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Призма-отбой")
    parser.add_argument("--difficulty", choices=["normal", "hard"], default="normal")
    main(parser.parse_args().difficulty)
