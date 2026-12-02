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
from game import Game

class Tournament:

    # Este método ya está implementado
    def __init__(self, players: tuple[Player, ...],
                       n_rounds: int = 100,
                       error: float = 0.0,
                       repetitions: int = 2):
        """
        All-against-all tournament

        Parameters:
            - players (tuple[Player, ...]): tuple of players that will play the
         tournament
            - n_rounds (int = 100): number of rounds in the game
            - error (float = 0.0): error probability (in base 1)
            - repetitions (int = 2): number of games each player plays against
         the rest
        """

        self.players = players
        self.n_rounds = n_rounds
        self.error = error
        self.repetitions = repetitions

        # This is a key variable of the class. It is intended to store the
        # ongoing ranking of the tournament. It is a dictionary whose keys are
        # the players in the tournament, and its corresponding values are the
        # points obtained in their interactions with each other. In the end, to
        # see the winner, it will be enough to sort this dictionary by the
        # values.
        self.ranking = {player: 0.0 for player in self.players}  # initial vals


    def sort_ranking(self) -> None:
        """Sort the ranking by the value (score)"""
        self.ranking = dict(sorted(self.ranking.items(),
                                   key=lambda item: item[1],
                                   reverse=True))


    #pista: utiliza 'itertools.combinations' para hacer los cruces
    def play(self) -> None:
        """
        Main call of the class. It must simulate the championship and update
        the variable 'self.ranking' with the accumulated points obtained by
        each player in their interactions.
        """
        for player1, player2 in itertools.combinations(self.players, 2):
            for i in range(self.repetitions):
                player1.clean_history()
                player2.clean_history()
                game = Game(player1, player2, self.n_rounds, self.error)
                game.play()
                self.ranking[player1] += game.get_score()[0]
                self.ranking[player2] += game.get_score()[1]

        self.sort_ranking()


    def plot_results(self):
        """
        Plots a bar chart of the final ranking. On the x-axis should appear
        the names of the sorted ranking of players participating in the
        tournament. On the y-axis the points obtained.
        """
        self.sort_ranking()
        names = [player.name for player in self.ranking.keys()]
        scores = list(self.ranking.values())

        bars = plt.bar(names, scores)
        plt.bar_label(bars, labels=[f"{score:g}" for score in scores], padding=3)
        plt.xlabel('Players')
        plt.ylabel('Scores')
        plt.title('Tournament Results')
        plt.margins(y=0.1)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()