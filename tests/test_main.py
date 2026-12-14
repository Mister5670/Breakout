import argparse
import io
import json
import os
import runpy
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import pygame

import main
from game.field import FLOOR
from game.session import Session


class MainTests(unittest.TestCase):
    def test_arguments(self):
        defaults = main.parse_args([])
        self.assertEqual((defaults.player, defaults.difficulty, defaults.lives), ("Игрок", "normal", 3))
        chosen = main.parse_args(["--player", "Alex", "--lives", "2", "--difficulty", "hard"])
        self.assertEqual((chosen.player, chosen.difficulty, chosen.lives), ("Alex", "hard", 2))
        for values in [["--lives", "0"], ["--difficulty", "fast"]]:
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                main.parse_args(values)

    def test_entry_point_saves_on_quit(self):
        quit_event = pygame.event.Event(pygame.QUIT)
        with patch.dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy"):
            with patch.object(sys, "argv", ["main.py"]), patch.object(pygame.event, "get", return_value=[quit_event]):
                with patch("game.results.save_result") as save, redirect_stdout(io.StringIO()):
                    runpy.run_module("main", run_name="__main__")
                    save.assert_called_once()
        self.assertFalse(pygame.get_init())

    def test_finish_restart_and_exit(self):
        first = Session(1, "hard")
        first.ball.rect.topleft = (80, FLOOR - 1)
        first.ball.dy = 2
        second = Session(1, "hard")
        options = main.parse_args(["--lives", "1", "--difficulty", "hard"])
        events = [[pygame.event.Event(pygame.KEYDOWN, key=key)]
                  for key in (pygame.K_SPACE, pygame.K_r, pygame.K_ESCAPE)]
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            with patch.dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy"):
                with patch.object(main, "Session", side_effect=[first, second]), patch.object(main, "RESULTS", Path(tmp)):
                    with patch.object(pygame.event, "get", side_effect=events), patch.object(pygame.time, "Clock") as clock:
                        clock.return_value.tick.return_value = 17
                        main.run(options)
            records = [json.loads(p.read_text(encoding="utf-8")) for p in Path(tmp).glob("*.json")]
            self.assertCountEqual([row["outcome"] for row in records], ["lost", "interrupted"])

    def test_save_error_is_reported(self):
        options = argparse.Namespace(lives=3, player="Alex")
        with patch.object(main, "save_result", side_effect=OSError("disk")), redirect_stdout(io.StringIO()) as output:
            main.record(Session(3, "normal"), options)
        self.assertIn("disk", output.getvalue())

    def test_ball_travels_further_on_hard_in_the_same_time(self):
        for difficulty, steps in [("normal", 6), ("hard", 9)]:
            with self.subTest(difficulty=difficulty):
                options = main.parse_args(["--difficulty", difficulty])
                game = Session(3, difficulty)
                start = game.ball.rect.y
                events = [[pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)],
                          [], [pygame.event.Event(pygame.QUIT)]]
                with patch.dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy"):
                    with patch.object(main, "Session", return_value=game), patch.object(main, "record"):
                        with patch.object(pygame.event, "get", side_effect=events), patch.object(pygame.time, "Clock") as clock:
                            clock.return_value.tick.return_value = 50  # Два кадра по 50 мс.
                            main.run(options)
                self.assertEqual(game.ball.rect.y - start, steps * game.ball.dy)
