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

from dpi.dilemma import Dilemma


class Player(ABC):

    # Este método ya está implementado
    @abstractmethod
    def __init__(self, dilemma: Dilemma, name: str = ""):
        """
        Abstract class that represents a generic player

        Parameters:
            - name (str): the name of the strategy
            - dilemma (Dilemma): the dilemma that this player will play
        """

        self.name = name
        self.dilemma = dilemma

        self.history  = []  # This is the main variable of this class. It is
                            # intended to store all the history of actions
                            # performed by this player.
                            # Example: [C, C, D, D, D] <- So far, the
                            # interaction lasts five rounds. In the first one,
                            # this player cooperated. In the second, he also
                            # cooperated. In the third, he defected. Etc.


    # Este método ya está implementado
    @abstractmethod
    def strategy(self, opponent: Player) -> int:
        """
        Main call of the class. Gives the action for the following round of the
        interaction, based on the history

        Parameters:
            - opponent (Player): is another instance of Player.

        Results:
            - An integer representing Cooperation (C=0) or Defection (D=1)
        """
        pass


    def compute_scores(self, opponent: Player) -> tuple[float, float]:
        """
        Compute the scores for a given opponent

        Parameters:
            - opponent (Player): is another instance of Player.

        Results:
            - A tuple of two floats, where the first value is the current
            player's payoff, and the second value is the opponent's payoff.
        """
        raise NotImplementedError


    # Este método ya está implementado
    def clean_history(self):
        """Resets the history of the current player"""
        self.history = []


# A continuación se representan las 5 estrategias básicas del juego de Nicky Case

class Cooperator(Player):

    def __init__(self, dilemma: Dilemma, name: str = ""):
        """Cooperator"""
        raise NotImplementedError


    def strategy(self, opponent: Player) -> int:
        """Cooperates always"""
        


class Defector(Player):

    def __init__(self, dilemma: Dilemma, name: str = ""):
        """Defector"""
        raise NotImplementedError


    def strategy(self, opponent: Player) -> int:
        """Defects always"""
        raise NotImplementedError


class Tft(Player):

    def __init__(self, dilemma: Dilemma, name: str = ""):
        """Tit-for-tat"""
        raise NotImplementedError


    def strategy(self, opponent: Player) -> int:
        """Cooperates first, then repeat last action of the opponent"""
        raise NotImplementedError


class Grudger(Player):

    def __init__(self, dilemma: Dilemma, name: str = ""):
        """Grudger"""
        raise NotImplementedError


    def strategy(self, opponent: Player) -> int:
        """
        Cooperates always, but if opponent ever defects, it will defect for the
        rest of the game
        """
        raise NotImplementedError


class Detective4MovsTft(Player):

    def __init__(self, dilemma: Dilemma, name: str = ""):
        """Four movement - tit for tat detective"""
        raise NotImplementedError


    def strategy(self, opponent: Player) -> int:
        """
        Starts with a fixed sequence of actions: [C,D,C,C]. After that, if
        the opponent has ever defected, plays 'TFT'. If not, plays 'Defector'.
        """
        raise NotImplementedError