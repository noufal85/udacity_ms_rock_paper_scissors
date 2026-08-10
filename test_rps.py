import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import rps


class RecordingPlayer(rps.Player):
    def __init__(self, moves):
        self.moves = iter(moves)
        self.learned = []

    def move(self):
        return next(self.moves)

    def learn(self, my_move, their_move):
        self.learned.append((my_move, their_move))


class RockPaperScissorsTests(unittest.TestCase):
    def test_beats_uses_standard_rules(self):
        self.assertTrue(rps.beats("rock", "scissors"))
        self.assertTrue(rps.beats("paper", "rock"))
        self.assertTrue(rps.beats("scissors", "paper"))
        self.assertFalse(rps.beats("rock", "paper"))

    def test_player_always_plays_rock(self):
        player = rps.Player()

        self.assertEqual(player.move(), "rock")

    def test_rock_player_is_a_player_that_plays_rock(self):
        player = rps.RockPlayer()

        self.assertIsInstance(player, rps.Player)
        self.assertEqual(player.move(), "rock")

    def test_random_player_returns_a_valid_move(self):
        player = rps.RandomPlayer()

        with patch("rps.random.choice", return_value="paper"):
            self.assertEqual(player.move(), "paper")

    def test_human_player_retries_invalid_input(self):
        player = rps.HumanPlayer()
        output = io.StringIO()

        with patch("builtins.input", side_effect=["roxk", "scissors"]):
            with redirect_stdout(output):
                move = player.move()

        self.assertEqual(move, "scissors")
        self.assertIn("Invalid move", output.getvalue())

    def test_reflect_player_uses_previous_opponent_move(self):
        player = rps.ReflectPlayer()

        self.assertEqual(player.move(), "rock")
        player.learn("scissors", "paper")
        self.assertEqual(player.move(), "paper")

    def test_cycle_player_uses_the_next_move(self):
        player = rps.CyclePlayer()

        self.assertEqual(player.move(), "rock")
        player.learn("rock", "paper")
        self.assertEqual(player.move(), "paper")
        player.learn("paper", "scissors")
        self.assertEqual(player.move(), "scissors")
        player.learn("scissors", "rock")
        self.assertEqual(player.move(), "rock")

    def test_game_scores_round_and_teaches_both_players(self):
        player_one = RecordingPlayer(["paper"])
        player_two = RecordingPlayer(["rock"])
        game = rps.Game(player_one, player_two)
        output = io.StringIO()

        with redirect_stdout(output):
            winner = game.play_round()

        self.assertEqual(winner, "Player 1")
        self.assertEqual(game.p1_score, 1)
        self.assertEqual(game.p2_score, 0)
        self.assertEqual(player_one.learned, [("paper", "rock")])
        self.assertEqual(player_two.learned, [("rock", "paper")])
        self.assertIn("Score", output.getvalue())

    def test_game_announces_final_result_after_multiple_rounds(self):
        player_one = RecordingPlayer(["rock", "paper", "scissors"])
        player_two = RecordingPlayer(["scissors", "paper", "paper"])
        game = rps.Game(player_one, player_two)
        output = io.StringIO()

        with redirect_stdout(output):
            game.play_game(3)

        self.assertEqual(game.rounds_played, 3)
        self.assertEqual(game.p1_score, 2)
        self.assertEqual(game.p2_score, 0)
        self.assertIn("Final score", output.getvalue())
        self.assertIn("Player 1 wins", output.getvalue())


if __name__ == "__main__":
    unittest.main()
