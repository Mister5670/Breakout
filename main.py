"""Запуск окна и управление платформой."""

import pygame

from game.field import SIZE, WINDOW, Paddle, direction_from_keys, draw_field


def main():
    """Открыть окно и перерисовывать поле, пока игрок его не закроет."""
    pygame.init()
    window = pygame.display.set_mode(WINDOW)
    pygame.display.set_caption("Призма-отбой")
    field = pygame.Surface(SIZE)
    clock = pygame.time.Clock()
    paddle = Paddle()
    running = True
    while running:
        seconds = min(clock.tick(60) / 1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
        paddle.move(direction_from_keys(pygame.key.get_pressed()), seconds)
        draw_field(field)
        paddle.draw(field)
        pygame.transform.scale(field, WINDOW, window)
        pygame.display.flip()
    pygame.quit()


if __name__ == '__main__':
    main()
