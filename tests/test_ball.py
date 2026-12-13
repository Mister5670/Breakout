import unittest

import pygame

from game.ball import Ball
from game.field import CORAL, FLOOR, LEFT, RIGHT, SIZE, TOP, Paddle


class BallTests(unittest.TestCase):
    def setUp(self):
        self.paddle = Paddle()
        self.ball = Ball(self.paddle)

    def test_serve_follows_paddle_and_aims_inward(self):
        self.assertEqual(self.ball.dx, -1)
        self.paddle.move(-1, 2)
        self.ball.serve(self.paddle)
        self.assertEqual(self.ball.rect.centerx, self.paddle.rect.centerx)
        self.assertLess(self.ball.rect.bottom, self.paddle.rect.top)
        self.assertEqual(self.ball.dx, 1)

    def test_walls_and_ceiling(self):
        for x, dx, bounced in [(LEFT, -1, 1), (RIGHT - 4, 1, -1)]:
            self.ball.rect.topleft = (x, TOP)
            self.ball.dx, self.ball.dy = dx, -2
            self.ball.step(self.paddle)
            self.assertEqual((self.ball.dx, self.ball.dy), (bounced, 2))
            self.assertEqual(self.ball.rect.topleft, (x, TOP))

    def test_paddle_changes_direction_at_edges(self):
        for offset, expected_dx in [(-9, -2), (0, 1), (9, 2)]:
            self.ball.rect.midbottom = (self.paddle.rect.centerx + offset, self.paddle.rect.top)
            self.ball.dx, self.ball.dy = 1, 2
            self.ball.step(self.paddle)
            self.assertEqual((self.ball.dx, self.ball.dy), (expected_dx, -2))
            self.assertEqual(self.ball.rect.bottom, self.paddle.rect.top)

    def test_miss_and_rendering(self):
        self.ball.rect.topleft = (LEFT + 10, FLOOR - 2)
        self.ball.dy = 2
        self.assertFalse(self.ball.missed())
        self.ball.step(self.paddle)
        self.assertTrue(self.ball.missed())
        surface = pygame.Surface(SIZE)
        self.ball.draw(surface)
        self.assertEqual(surface.get_at(self.ball.rect.topleft)[:3], CORAL)
