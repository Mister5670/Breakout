"""Точка входа: аргументы, окно Pygame, ввод и игровой цикл."""

import argparse
from pathlib import Path

import pygame

from game.field import SIZE, WINDOW, direction_from_keys
from game.results import save_result
from game.session import Session

RESULTS = Path(__file__).resolve().parent / "results"


def parse_args(argv=None):
    """Прочитать имя игрока, сложность и число попыток из командной строки."""
    parser = argparse.ArgumentParser(description="Призма-отбой — разбей все кирпичи")
    parser.add_argument("--player", default="Игрок", help="имя для таблицы результатов")
    parser.add_argument("--difficulty", choices=["normal", "hard"], default="normal",
                        help="normal — неподвижные ряды, hard — быстрый мяч и живые ряды")
    parser.add_argument("--lives", type=int, choices=range(1, 10), default=3, help="число попыток")
    return parser.parse_args(argv)


def record(session, options):
    """Записать результат и показать в консоли путь или причину ошибки записи."""
    try:
        path = save_result(session, options.player, options.lives, RESULTS)
        print(f"Результат сохранён: {path}")
    except OSError as error:
        print(f"Не удалось сохранить результат: {error}")


def run(options):
    """Обрабатывать ввод, обновлять состояние партии и выводить кадры."""
    pygame.init()
    try:
        window = pygame.display.set_mode(WINDOW)
        pygame.display.set_caption("Призма-отбой | Breakout")
        field = pygame.Surface(SIZE)
        font = pygame.font.SysFont("arial", 10, bold=True)
        clock = pygame.time.Clock()
        session = Session(options.lives, options.difficulty)
        steps_per_second = 90 if options.difficulty == "hard" else 60
        steps = 0.0
        while True:
            seconds = min(clock.tick(60) / 1000, 0.05)
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    if session.state in ("ready", "playing"):
                        record(session, options)
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        session.launch()
                    elif event.key == pygame.K_r and session.state in ("won", "lost"):
                        session = Session(options.lives, options.difficulty)
                        steps = 0.0

            session.move(direction_from_keys(pygame.key.get_pressed()), seconds)
            # Дробный остаток остаётся до следующего кадра. Так скорость не зависит от FPS.
            steps += seconds * steps_per_second
            while steps >= 1:
                if session.step():
                    record(session, options)
                steps -= 1

            session.draw(field, font)
            pygame.transform.scale(field, WINDOW, window)
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == '__main__':
    run(parse_args())
