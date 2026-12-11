from player import *
from dilemma import Dilemma
from evolution import Evolution


dilemma = Dilemma(2, -1, 3, 0)

cooperator_player = Cooperator(dilemma, "cooperator")
defector_player = Defector(dilemma, "defector")
tft_player = Tft(dilemma, "tft")
grudyer_player = Grudger(dilemma, "grudger")
detective4MovsTft_player = Detective4MovsTft(dilemma, "detective4MovsTft")
skeptic_player = Skeptic(dilemma, "skeptic")


all_players = (cooperator_player, defector_player, tft_player, grudyer_player, detective4MovsTft_player, skeptic_player)

evolution = Evolution(all_players, n_rounds=125, error=0.03,
                      repetitions=2, generations=100, reproductivity=0.2,
                      initial_population=(15, 5, 5, 5, 5, 5))

evolution.play(True)