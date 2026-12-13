import unittest

import pygame

from game.ball import Ball
from game.bricks import BRICK_HEIGHT, BRICK_WIDTH, COLORS, WALL_TOP, Wall
from game.display import draw_number
from game.field import FRAME, LEFT, RIGHT, SIZE, Paddle


class BrickTests(unittest.TestCase):
    def setUp(self):
        self.wall = Wall()
        self.paddle = Paddle()
        self.ball = Ball(self.paddle)

    def test_six_complete_rows_without_gaps(self):
        self.assertEqual(len(self.wall.bricks), 108)
        self.assertEqual(len(set(COLORS)), 6)
        for row, color in enumerate(COLORS):
            actual = [rect for rect, brick_color in self.wall.bricks if brick_color == color]
            expected = [pygame.Rect(x, 62 + row * 7, 16, 7) for x in range(LEFT, RIGHT, 16)]
            self.assertCountEqual(actual, expected)

    def test_one_hit_one_point(self):
        rect = self.wall.bricks[0][0].copy()
        size = len(self.wall.bricks)
        self.assertTrue(self.wall.hit(rect))
        self.assertFalse(self.wall.hit(rect))
        self.assertEqual(len(self.wall.bricks), size - 1)
        self.assertEqual(self.wall.score, 1)

    def test_rows_carry_gaps_around_both_edges(self):
        # В первых двух рядах проверяем перенос просвета через границу.
        for row, gap_column in enumerate([17, 0, 6, 6, 6, 6]):
            cell = pygame.Rect(LEFT + gap_column * BRICK_WIDTH,
                               WALL_TOP + row * BRICK_HEIGHT, BRICK_WIDTH, BRICK_HEIGHT)
            self.assertTrue(self.wall.hit(cell))
        before = [(rect.copy(), color) for rect, color in self.wall.bricks]
        self.wall.shift_rows()
        self.assertEqual((len(self.wall.bricks), self.wall.score), (102, 6))
        for row, gap in enumerate([0, 17, 7, 5, 7, 5]):
            actual = [rect.x for rect, color in self.wall.bricks if color == COLORS[row]]
            expected = [LEFT + n * BRICK_WIDTH for n in range(18) if n != gap]
            self.assertCountEqual(actual, expected)
        for _ in range(17):
            self.wall.shift_rows()
        self.assertEqual(self.wall.bricks, before)

    def test_ball_reports_only_paddle_contact(self):
        self.ball.rect.midtop = self.wall.bricks[-1][0].midbottom
        self.assertFalse(self.ball.step(self.paddle, self.wall))
        self.assertEqual(self.wall.score, 1)
        self.ball.rect.midbottom = self.paddle.rect.midtop
        self.ball.dy = 2
        self.assertTrue(self.ball.step(self.paddle, self.wall))
        self.assertFalse(self.ball.step(self.paddle, self.wall))

    def test_horizontal_and_vertical_bounces(self):
        brick = pygame.Rect(120, 80, 16, 7)
        for start, velocity, expected in [
            ((116, 81), (1, 2), (-1, 2)),
            ((124, 87), (1, -2), (1, 2)),
            ((124, 76), (1, 2), (1, -2)),
        ]:
            self.wall.bricks = [(brick, COLORS[0])]
            self.ball.rect.topleft = start
            self.ball.dx, self.ball.dy = velocity
            self.ball.step(self.paddle, self.wall)
            self.assertEqual((self.ball.dx, self.ball.dy), expected)
            self.assertFalse(self.ball.rect.colliderect(brick))

    def test_wall_and_score_pixels(self):
        surface = pygame.Surface(SIZE)
        self.wall.draw(surface)
        draw_number(surface, "037", 112)
        self.assertEqual(surface.get_at((LEFT + 1, 63))[:3], COLORS[0])
        self.assertEqual(surface.get_at((112, 3))[:3], FRAME)
