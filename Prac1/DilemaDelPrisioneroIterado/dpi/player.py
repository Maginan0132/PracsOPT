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

from dilemma import Dilemma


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
        
        # Get the last actions of both players
        my_action = self.history[-1]
        opponent_action = opponent.history[-1]

        payoff = self.dilemma.evaluate_result(my_action, opponent_action)

        return payoff


    # Este método ya está implementado
    def clean_history(self):
        """Resets the history of the current player"""
        self.history = []


# A continuación se representan las 5 estrategias básicas del juego de Nicky Case

class Cooperator(Player):
    def __init__(self, dilemma, name = ""):
        super().__init__(dilemma, name)

    def strategy(self, opponent: Player) -> int:
        return 0  # Always cooperates
        


class Defector(Player):
    def __init__(self, dilemma, name = ""):
        super().__init__(dilemma, name)

    def strategy(self, opponent: Player) -> int:
        return 1  # Always defects


class Tft(Player):
    def __init__(self, dilemma, name = ""):
        super().__init__(dilemma, name)

    def strategy(self, opponent: Player) -> int:
        if len(opponent.history) == 0:
            return 0  # Cooperates in the first round
        else:
            return opponent.history[-1]  # Mimics the opponent's last action


class Grudger(Player):
    def __init__(self, dilemma, name = ""):
        super().__init__(dilemma, name)

    def strategy(self, opponent: Player) -> int:
        if 1 in opponent.history:
            return 1  # Defects if the opponent has ever defected
        else:
            return 0  # Cooperates otherwise


class Detective4MovsTft(Player):
    def __init__(self, dilemma, name = ""):
        super().__init__(dilemma, name)

    def strategy(self, opponent: Player) -> int:
        """
        Starts with a fixed sequence of actions: [C,D,C,C]. After that, if
        the opponent has ever defected, plays 'TFT'. If not, plays 'Defector'.
        """
        if len(self.history) < 4:
            return [0, 1, 0, 0][len(self.history)]  # Fixed sequence for the first four moves
        else:
            if 1 in opponent.history:
                return opponent.history[-1]  # Mimics the opponent's last action (TFT)
            else:
                return 1  # Defects if the opponent has never defected

# Implementación de la estrategia de los alumnos
class Skeptic(Player):
    MAX_TRUST = 3
    THRESHOLD = 1

    def __init__(self, dilemma, name=""):
        super().__init__(dilemma, name)
        self.trust = self.MAX_TRUST

    def strategy(self, opponent: Player) -> int:
        if not self.history:                  # nueva partida: reiniciar estado
            self.trust = self.MAX_TRUST
            return 0                          # primera ronda: cooperar
        if opponent.history[-1] == 0:
            self.trust = min(self.MAX_TRUST, self.trust + 1)
        else:
            self.trust = max(0, self.trust - 1)
        return 0 if self.trust >= self.THRESHOLD else 1