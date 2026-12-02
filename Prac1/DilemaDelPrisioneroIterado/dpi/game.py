from __future__ import annotations

from abc import ABC, abstractmethod
import numpy as np
import numpy.typing as npt
import copy
import math
import matplotlib.pyplot as plt
import typing
import itertools
import random

from player import Player

class Game:

    # Este método ya está implementado
    def __init__(self, player_1: Player,
                       player_2: Player,
                       n_rounds: int = 100,
                       error: float = 0.0):
        """
        Game class to represent an iterative dilema

        Parameters:
            - player_1 (Player): first player of the game
            - player_2 (Player): second player of the game
            - n_rounds (int = 100): number of rounds in the game
            - error (float = 0.0): error probability (in base 1)
        """

        assert n_rounds > 0, "'n_rounds' should be greater than 0"

        self.player_1 = player_1
        self.player_2 = player_2
        self.n_rounds = n_rounds
        self.error = error

        self.score = (0.0, 0.0)  # this variable will store the final result of
                                 # the game, once the 'play()' function has
                                 # been called. The two values of the tuple
                                 # correspond to the points scored by the first
                                 # and second player, respectively.


    def play(self, do_print: bool = False) -> None:
        """
        Main call of the class. Play the game.
        Stores the final result in 'self.score'

        Parameters
            - do_print (bool = False): if True, should print the ongoing
            results at the end of each round (i.e. print round number, last
            actions of both players and ongoing score).
        """
        for round in range(self.n_rounds):
            # Get the actions of both players
            action_1 = self.player_1.strategy(self.player_2)
            action_2 = self.player_2.strategy(self.player_1)

            # Introduce error in the actions based on the error probability
            if random.random() < self.error:
                action_1 = 1 - action_1  # Flip action for player 1
            if random.random() < self.error:
                action_2 = 1 - action_2  # Flip action for player 2

            # Update the history of both players
            self.player_1.history.append(action_1)
            self.player_2.history.append(action_2)

            # Compute the scores for this round
            round_score = self.player_1.compute_scores(self.player_2)
            self.score = (self.score[0] + round_score[0], self.score[1] + round_score[1])

            if do_print:
                print(f"Round {round + 1}: Player 1 action: {action_1}, Player 2 action: {action_2}, Score: {self.score}")

    def get_score(self) -> tuple[float, float]:
        """
        Returns the score of a given player after the game has been played.

        Parameters:
            - player (Player): the player whose score is to be retrieved.

        Returns:
            - tuple[float, float]: the score of the specified player.
        """
        return self.score