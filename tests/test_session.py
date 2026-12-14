import unittest

import pygame

from game.bricks import BRICK_WIDTH
from game.field import FLOOR, LEFT, MINT, SIZE, TOP
from game.session import Session


class SessionTests(unittest.TestCase):
    def setUp(self):
        self.game = Session(2, "normal")

    def miss(self):
        self.game.ball.rect.topleft = (80, FLOOR - 1)
        self.game.ball.dy = 2
        return self.game.step()

    def test_ready_and_launch(self):
        self.game.move(-1, 0.1)
        self.assertEqual(self.game.ball.rect.centerx, self.game.paddle.rect.centerx)
        self.assertFalse(self.game.step())
        self.game.launch()
        self.game.launch()
        self.assertEqual(self.game.serves, 1)
        old_y = self.game.ball.rect.y
        self.game.step()
        self.assertLess(self.game.ball.rect.y, old_y)

    def test_lives_then_loss(self):
        self.game.launch()
        self.assertFalse(self.miss())
        self.assertEqual((self.game.state, self.game.lives), ("ready", 1))
        self.game.launch()
        self.assertTrue(self.miss())
        self.assertEqual((self.game.state, self.game.lives), ("lost", 0))
        self.assertFalse(self.game.step())

    def test_last_brick_wins_and_freezes(self):
        self.game.wall.bricks = [self.game.wall.bricks[0]]
        brick = self.game.wall.bricks[0][0]
        self.game.ball.rect.midtop = brick.midbottom
        self.game.launch()
        self.assertTrue(self.game.step())
        self.assertEqual((self.game.state, self.game.wall.score), ("won", 1))
        before = self.game.paddle.rect.copy()
        self.game.move(-1, 1)
        self.assertEqual(self.game.paddle.rect, before)
        self.assertFalse(self.game.step())

    def test_all_states_draw(self):
        pygame.font.init()
        font = pygame.font.Font(None, 14)
        for difficulty in ("normal", "hard"):
            self.game.difficulty = difficulty
            for state in ("ready", "playing", "won", "lost"):
                self.game.state = state
                surface = pygame.Surface(SIZE)
                self.game.draw(surface, font)
                self.assertEqual(surface.get_at((42, 215))[:3], MINT)
                # У подсказки есть пиксели только до подачи или после окончания.
                label = surface.subsurface((70, 145, 260, 24))
                self.assertEqual(bool(pygame.mask.from_threshold(label, (193, 184, 184), (70, 70, 70)).count()),
                                 state != "playing")

    def test_paddle_shifts_rows_once_only_on_hard(self):
        for difficulty in ("normal", "hard"):
            with self.subTest(difficulty=difficulty):
                game = Session(3, difficulty)
                red = game.wall.bricks[0][0]
                orange = game.wall.bricks[19][0]
                start = (red.x, orange.x)
                game.launch()
                game.ball.rect.midbottom = game.paddle.rect.midtop
                game.ball.dy = 2
                game.step()
                moved = (start[0] + BRICK_WIDTH, start[1] - BRICK_WIDTH)
                expected = moved if difficulty == "hard" else start
                self.assertEqual((red.x, orange.x), expected)
                game.step()
                self.assertEqual((red.x, orange.x), expected)
                self.assertEqual((game.wall.score, len(game.wall.bricks)), (0, 108))

    def test_other_contacts_and_miss_leave_hard_rows_in_place(self):
        game = Session(2, "hard")
        red = game.wall.bricks[0][0]
        game.step()  # Ожидание подачи.
        game.launch()
        game.ball.rect.topleft = (LEFT, TOP)
        game.ball.dx, game.ball.dy = -1, -2
        game.step()  # Стенка и потолок.
        game.ball.rect.midtop = game.wall.bricks[-1][0].midbottom
        game.ball.dy = -2
        game.step()  # Кирпич.
        self.assertEqual(game.wall.score, 1)
        game.ball.rect.topleft = (LEFT, FLOOR)
        game.ball.dy = 2
        game.step()  # Промах и подготовка следующей подачи.
        self.assertEqual((red.x, game.state, game.lives), (LEFT, "ready", 1))

    def test_last_brick_can_be_hit_after_it_moves(self):
        game = Session(1, "hard")
        game.wall.bricks = [game.wall.bricks[0]]
        brick = game.wall.bricks[0][0]
        game.launch()
        game.ball.rect.midbottom = game.paddle.rect.midtop
        game.ball.dy = 2
        game.step()
        self.assertEqual(brick.left, LEFT + BRICK_WIDTH)
        game.ball.rect.midtop = brick.midbottom
        self.assertTrue(game.step())
        self.assertEqual((game.state, game.wall.score), ("won", 1))
