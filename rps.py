#!/usr/bin/env python3

"""A playable, object-oriented Rock Paper Scissors game."""

import random


moves = ["rock", "paper", "scissors"]


class Player:
    """Base player that always chooses rock."""

    def move(self):
        """Return this player's move."""
        return "rock"

    def learn(self, my_move, their_move):
        """Remember the round when a strategy needs to do so."""


class RockPlayer(Player):
    """Player that always chooses rock."""

    def move(self):
        """Return rock."""
        return "rock"


class RandomPlayer(Player):
    """Player that chooses a move randomly."""

    def move(self):
        """Return a random move."""
        return random.choice(moves)


class HumanPlayer(Player):
    """Player that reads a valid move from the keyboard."""

    def move(self):
        """Prompt until the user enters rock, paper, or scissors."""
        while True:
            move = input("Choose your move (rock, paper, or scissors): ")
            move = move.strip().lower()
            if move in moves:
                return move
            print("Invalid move. Please choose rock, paper, or scissors.")


class ReflectPlayer(Player):
    """Player that repeats the opponent's previous move."""

    def __init__(self):
        self.their_move = None

    def move(self):
        """Return the opponent's previous move or rock on round one."""
        return self.their_move or "rock"

    def learn(self, my_move, their_move):
        """Remember the opponent's move for the next round."""
        self.their_move = their_move


class CyclePlayer(Player):
    """Player that cycles through rock, paper, and scissors."""

    def __init__(self):
        self.my_move = None

    def move(self):
        """Return the next move in the cycle."""
        if self.my_move is None:
            return moves[0]
        next_index = (moves.index(self.my_move) + 1) % len(moves)
        return moves[next_index]

    def learn(self, my_move, their_move):
        """Remember this player's move for the next round."""
        self.my_move = my_move


def beats(one, two):
    """Return True when the first move beats the second move."""
    return ((one == "rock" and two == "scissors") or
            (one == "scissors" and two == "paper") or
            (one == "paper" and two == "rock"))


class Game:
    """Manage rounds, scores, and learning for two players."""

    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.p1_score = 0
        self.p2_score = 0
        self.rounds_played = 0

    def play_round(self):
        """Play one round, update the score, and teach both players."""
        move1 = self.p1.move()
        move2 = self.p2.move()
        print(f"Player 1: {move1}")
        print(f"Player 2: {move2}")

        if move1 == move2:
            winner = "Tie"
            print("It's a tie!")
        elif beats(move1, move2):
            winner = "Player 1"
            self.p1_score += 1
            print("Player 1 wins the round!")
        else:
            winner = "Player 2"
            self.p2_score += 1
            print("Player 2 wins the round!")

        self.p1.learn(move1, move2)
        self.p2.learn(move2, move1)
        self.rounds_played += 1
        print(
            f"Score - Player 1: {self.p1_score}, "
            f"Player 2: {self.p2_score}"
        )
        return winner

    def play_game(self, rounds=3):
        """Play a match and announce the final result."""
        if rounds < 1:
            raise ValueError("A game must contain at least one round.")

        print("Game start!")
        for round_number in range(1, rounds + 1):
            print(f"\nRound {round_number}:")
            self.play_round()

        print("\nGame over!")
        if self.p1_score == self.p2_score:
            print("The game ends in a tie.")
        elif self.p1_score > self.p2_score:
            print("Player 1 wins the game!")
        else:
            print("Player 2 wins the game!")
        print(
            f"Final score - Player 1: {self.p1_score}, "
            f"Player 2: {self.p2_score}"
        )


def main():
    """Start a human-versus-random-player match."""
    game = Game(HumanPlayer(), RandomPlayer())
    game.play_game()


if __name__ == "__main__":
    main()
