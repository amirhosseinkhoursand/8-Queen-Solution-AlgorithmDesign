"""برای اجرای آزمون‌ها از دستور python -m unittest -v استفاده کنید."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from main import main
from solver import QueensSolver


class SolverTests(unittest.TestCase):
    def test_safety(self):
        solver = QueensSolver()
        solver.queens[0] = 3
        self.assertFalse(solver.is_safe(1, 3))
        self.assertFalse(solver.is_safe(1, 2))
        self.assertFalse(solver.is_safe(1, 4))
        self.assertTrue(solver.is_safe(1, 5))

    def test_all_boards_independently(self):
        solver = QueensSolver()
        boards = []
        self.assertEqual(solver.solve_n_queens(True, on_solution=boards.append), 92)
        self.assertEqual(len(boards), 92)
        self.assertEqual(len(set(map(tuple, boards))), 92)
        for board in boards:
            self.assertEqual(sorted(board), list(range(8)))
            # روی هر قطر، مجموع یا تفاضل شماره سطر و ستون ثابت است.
            self.assertEqual(len({r + c for r, c in enumerate(board)}), 8)
            self.assertEqual(len({r - c for r, c in enumerate(board)}), 8)
        self.assertEqual(solver.queens, [-1] * 8)
        self.assertEqual(solver.solve_n_queens(), 1)
        self.assertEqual(solver.queens, boards[0])

    def test_small_boards(self):
        for size, expected in [(1, 1), (2, 0), (3, 0), (4, 2)]:
            self.assertEqual(QueensSolver(size).solve_n_queens(True), expected)

    def test_trace(self):
        events = []
        solver = QueensSolver()
        solver.solve_n_queens(on_step=events.append)
        attempts = sum(event.startswith("داریم ستون") for event in events)
        rejected = sum(event.startswith("این خونه امن نیست") for event in events)
        placed = sum(event.startswith("این خونه امنه") for event in events)
        removed = sum(event.startswith("عقب‌گرد کردیم") for event in events)
        self.assertGreater(removed, 0)
        self.assertEqual(attempts, rejected + placed)
        self.assertEqual(placed - removed, 8)

    def test_menu(self):
        output = StringIO()
        choices = ["x", "۲", "", "q", "1", "3", "4", "5", "6", "7"]
        with patch("builtins.input", side_effect=choices), redirect_stdout(output):
            main()
        text = output.getvalue()
        self.assertIn("لطفاً یک عدد", text)
        self.assertIn("جواب پیدا شد!", text)
        self.assertIn("جواب شماره 92\n", text)
        self.assertEqual(text.count("تعداد کل جواب‌ها: 92"), 2)
        self.assertIn("روی یک قطر", text)
        self.assertIn("O(N^2 * N!)", text)
