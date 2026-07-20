import unittest
from unittest.mock import patch, call
import project

class TestArcadeGame(unittest.TestCase):

    # --- ROCK PAPER SCISSORS TESTS ---

    def test_rock_paper_scissors_win_logic(self):
        """Validates the win/loss matrix for Rock Paper Scissors."""
        win_cases = [('r', 's'), ('s', 'p'), ('p', 'r')]
        loss_cases = [('r', 'p'), ('s', 'r'), ('p', 's'), ('r', 'r')]

        for player, opponent in win_cases:
            with self.subTest(player=player, opponent=opponent):
                self.assertTrue(project.is_win(player, opponent))

        for player, opponent in loss_cases:
            with self.subTest(player=player, opponent=opponent):
                self.assertFalse(project.is_win(player, opponent))

    @patch("builtins.print")
    @patch("random.choice", return_value="s")
    @patch("builtins.input", return_value="r")
    def test_rock_paper_scissors_execution(self, mock_input, mock_random, mock_print):
        """Tests game execution when player chooses Rock and computer chooses Scissors."""
        project.Rock_Paper_Scissors()
        mock_print.assert_any_call("You won!! 🎉")


    # --- TIC TAC TOE TESTS ---

    def test_tic_tac_toe_board_initialization(self):
        """Ensures the board initializes with 9 empty spaces."""
        board = project.Define_Board()
        self.assertEqual(len(board), 9)
        self.assertTrue(all(value == ' ' for value in board.values()))

    def test_tic_tac_toe_spot_testing(self):
        """Verifies spot availability checks function correctly."""
        board = project.Define_Board()
        board[5] = 'X'
        self.assertFalse(project.Check_Spot(board, 5))
        self.assertTrue(project.Check_Spot(board, 1))

    def test_tic_tac_toe_board_full_logic(self):
        """Ensures full board detection triggers only when all spots are filled."""
        board = project.Define_Board()
        self.assertFalse(project.Check_Full_Board(board))

        for i in range(1, 10):
            board[i] = 'X'
        self.assertTrue(project.Check_Full_Board(board))

    def test_tic_tac_toe_win_conditions(self):
        """Tests rows, columns, diagonals, and non-winning board states."""
        cases = [
            ("Row Win", {1:'X', 2:'X', 3:'X', 4:' ', 5:' ', 6:' ', 7:' ', 8:' ', 9:' '}, 'X', True),
            ("Col Win", {1:'O', 2:' ', 3:' ', 4:'O', 5:' ', 6:' ', 7:'O', 8:' ', 9:' '}, 'O', True),
            ("Diag Win", {1:' ', 2:'X', 3:' ', 4:' ', 5:'X', 6:' ', 7:' ', 8:' ', 9:'X'}, 'X', False),
            ("No Win", {1:'X', 2:'O', 3:'O', 4:' ', 5:' ', 6:' ', 7:' ', 8:' ', 9:' '}, 'X', False)
        ]

        for name, board, player, expected in cases:
            with self.subTest(case=name):
                self.assertEqual(project.Winner(board, player), expected)


    # --- GENERAL GAME FLOW TESTS ---

    @patch("builtins.input", side_effect=['5', 'abc', '2'])
    def test_getgame_input_validation(self, mock_input):
        """Ensures invalid inputs are rejected until a valid game ID (2) is provided."""
        result = project.getgame()
        self.assertEqual(result, 2)
        self.assertEqual(mock_input.call_count, 3)

    @patch("builtins.print")
    @patch("random.choice", return_value="It is certain")
    @patch("builtins.input", return_value="what will I be?")
    def test_magic_ball_game(self, mock_input, mock_random, mock_print):
        """Validates Magic 8-Ball game loop and output display."""
        project.Magic_Ball_Game()
        mock_print.assert_called_with("Magic Ball says: It is certain")


if __name__ == "__main__":
    unittest.main()
