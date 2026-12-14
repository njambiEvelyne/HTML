import unittest
from unittest.mock import patch

import Random_Number


class GuessingGameTests(unittest.TestCase):
    def test_normalize_guess_trims_and_ignores_case(self):
        self.assertEqual(Random_Number.normalize_guess("  Giraffe "), "giraffe")

    @patch("builtins.input", side_effect=["impossible", "HARD"])
    def test_difficulty_reprompts_until_valid(self, mock_input):
        self.assertEqual(Random_Number.choose_difficulty(), 2)
        self.assertEqual(mock_input.call_count, 2)

    @patch("builtins.input", side_effect=["", "elephant", "elephant", "giraffe"])
    def test_empty_and_repeated_guesses_do_not_use_attempts(self, mock_input):
        with patch("builtins.print") as mock_print:
            result = Random_Number.play_game(secret_word="giraffe", max_guesses=2)

        self.assertTrue(result)
        messages = [call.args[0] for call in mock_print.call_args_list]
        self.assertIn("Please enter a word.", messages)
        self.assertIn("You already guessed that word.", messages)

    @patch("builtins.input", return_value="q")
    def test_quit_returns_none(self, mock_input):
        self.assertIsNone(Random_Number.play_game(secret_word="giraffe"))

    @patch("builtins.input", side_effect=["elephant", "penguin", "dolphin"])
    def test_loss_reveals_secret_word(self, mock_input):
        with patch("builtins.print") as mock_print:
            result = Random_Number.play_game(secret_word="giraffe", max_guesses=3)

        self.assertFalse(result)
        mock_print.assert_called_with(
            "Out of guesses, you lose! The word was 'giraffe'."
        )


if __name__ == "__main__":
    unittest.main()
