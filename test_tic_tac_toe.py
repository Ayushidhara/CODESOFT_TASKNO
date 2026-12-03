import unittest

if __package__:
    from .tic_tac_toe import best_move, winner
else:
    from tic_tac_toe import best_move, winner


class MinimaxTests(unittest.TestCase):
    def test_detects_winner(self):
        self.assertEqual(winner(["X", "X", "X", "O", "", "O", "", "", ""]), "X")

    def test_ai_takes_immediate_win(self):
        board = ["O", "O", "", "X", "X", "", "", "", ""]
        self.assertEqual(best_move(board), 2)

    def test_ai_blocks_immediate_loss(self):
        board = ["X", "X", "", "O", "", "", "", "", ""]
        self.assertEqual(best_move(board), 2)

    def test_terminal_board_has_no_move(self):
        self.assertIsNone(best_move(["X", "X", "X", "O", "O", "", "", "", ""]))


if __name__ == "__main__":
    unittest.main()
