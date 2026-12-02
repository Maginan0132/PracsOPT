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

C = 0
D = 1

class Dilemma:

    def __init__(self, cc: float, cd: float, dc: float, dd: float):
        """
        Represents a 2x2 symmetric dilemma.

        Parameters:
            - cc (float): payoff for mutual cooperation
            - cd (float): payoff when one cooperates, but the opponent defects
            - dc (float): payoff when one defects, and the opponent cooperates
            - dd (float): payoff for mutual defection
        """
        self.cc = cc
        self.cd = cd
        self.dc = dc
        self.dd = dd


    @property
    def payoff_matrix(self) -> np.ndarray:
        """
        Symmetric pay-off matrix of the dilema

        Returns:
            - 2x2 np array of the matrix
        """
        return np.array([[self.cc, self.cd], [self.dc, self.dd]])


    def evaluate_result(self, a_1: int, a_2: int) -> tuple[float, float]:
        """
        Given two actions, returns the payoffs of the two players.

        Parameters:
            - a_1 (int): action of player 1 (C=0 or D=1)
            - a_2 (int): action of player 2 (C=0 or D=1)

        Returns:
            - tuple of two floats, being the first and second values the payoff
            for the first and second player, respectively.
        """
        if a_1 == C and a_2 == C:
            return (self.cc, self.cc)
        elif a_1 == C and a_2 == D:
            return (self.cd, self.dc)
        elif a_1 == D and a_2 == C:
            return (self.dc, self.cd)
        else:
            return (self.dd, self.dd)
