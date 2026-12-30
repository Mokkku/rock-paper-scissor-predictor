from random import choice
from predictor.predictor import Predictor
from time import monotonic
from cv2 import waitKey

MOVES = {"Closed_Fist": "rock", "Open_Palm": "paper", "Victory": "scissors",}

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
    def __init__(self, camera_feed):
        self.camera_feed = camera_feed

    def play(self):
        predictor = Predictor()
        state = "countdown"
        start = monotonic()

        while True:
            gesture = self.camera_feed.update()
            if gesture is None:
                break

            elapsed = monotonic() - start

            opponent = predictor.best_move()
            player = MOVES.get(gesture, "Unknown")

            if waitKey(1) & 0xFF == ord("q"):
                break

            if state == "countdown" and elapsed >= 3:
                if player == "Unknown":
                    print("Show rock, paper or scissors.")
                    start = monotonic()
                    continue

                opponent = predictor.best_move()  # before it learns this move

                predictor.update_accuracy(player)
                predictor.history.append(player)
                predictor.frequency[player] += 1

                print(predictor.general_accuracy)
                print(predictor.last_move_accuracy)
                result = beats(player, opponent)

                print(f"Bot: {opponent}, Player: {player}, {result}\n")
                state = "result"
                start = monotonic()
            elif state == "result" and elapsed >= 2:
                state = "countdown"
                start = monotonic()
