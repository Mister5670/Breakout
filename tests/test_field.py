import unittest
from collections import defaultdict

import pygame

from game.field import CORAL, FRAME, LEFT, MINT, RIGHT, SIZE, Paddle, direction_from_keys, draw_field


class FieldTests(unittest.TestCase):
    def test_movement_and_limits(self):
        paddle = Paddle()
        start = paddle.rect.x
        paddle.move(-1, 0.1)
        self.assertLess(paddle.rect.x, start)
        paddle.move(-1, 10)
        self.assertEqual(paddle.rect.left, LEFT)
        paddle.move(1, 10)
        self.assertEqual(paddle.rect.right, RIGHT)

    def test_keys_and_opposite_directions(self):
        for left, right in [(pygame.K_LEFT, pygame.K_RIGHT), (pygame.K_a, pygame.K_d)]:
            keys = defaultdict(bool)
            self.assertEqual(direction_from_keys(keys), 0)
            keys[left] = True
            self.assertEqual(direction_from_keys(keys), -1)
            keys[right] = True
            self.assertEqual(direction_from_keys(keys), 0)
            keys[left] = False
            self.assertEqual(direction_from_keys(keys), 1)

    def test_frame_and_paddle_are_drawn(self):
        surface = pygame.Surface(SIZE)
        draw_field(surface)
        paddle = Paddle()
        paddle.draw(surface)
        for point, color in [((60, 20), FRAME), ((42, 215), MINT),
                             (paddle.rect.topleft, CORAL), ((150, 150), (0, 0, 0))]:
            self.assertEqual(surface.get_at(point)[:3], color)
