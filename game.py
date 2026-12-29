from random import choice
from predictor import Predictor

def beats(m1, m2):
    if m1 == m2:
        return "Draw"
    match m1, m2:
        case "rock", "scissors":
            return "Win"
        case "paper", "rock":
            return "Win"
        case "scissors", "paper":
            return "Win"
        case _:
            return "Lose"

class Game:
    def __init__(self):
        pass

    def play(self):
        predictor = Predictor()
        while True:
            opponent = predictor.best_move()
            player = input("Move: ").strip().lower()

            if player == "quit":
                break
            if player not in ("rock", "paper", "scissors"):
                print("Type rock, paper or scissors.")
                continue

            predictor.update_accuracy(player)
            predictor.history.append(player)
            predictor.frequency[player] += 1

            print(predictor.general_accuracy)
            print(predictor.last_move_accuracy)
            result = beats(player, opponent)
            print(f"Bot: {opponent}, Player: {player}, {result}\n")
