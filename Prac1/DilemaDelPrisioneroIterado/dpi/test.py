from player import Cooperator, Defector, Tft
from dilemma import Dilemma
from evolution import Evolution


dilemma = Dilemma(2, -1, 3, 0)

cooperator_player = Cooperator(dilemma, "cooperator")
defector_player = Defector(dilemma, "defector")
tft_player = Tft(dilemma, "tft")

all_players = (cooperator_player, defector_player, tft_player)

evolution = Evolution(all_players, n_rounds=10, error=0.00,
                      repetitions=1, generations=10, reproductivity=0.2,
                      initial_population=(15, 5, 5))

evolution.play(True)