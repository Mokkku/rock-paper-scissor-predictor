import game.game as game
from math import log

def choose_frequent(frequencies):
    most_frequent = max(frequencies, key=frequencies.get)
    for move in ("paper", "rock", "scissors"):
        if game.beats(move, most_frequent) == "Win":
            return move

def calculate_probabilities(frequencies):
    total = sum(frequencies.values())
    probabilities = {k: v / total for k,v in frequencies.items()}
    return probabilities

class Predictor:
    def __init__(self):
        self.history = []
        self.frequency = {"rock": 1, "paper": 1, "scissors": 1}
        self.previous_moves = {}
        self.general_accuracy = 0
        self.last_move_accuracy = 0

    def current_probabilities(self):
        general = calculate_probabilities(self.frequency)
        last_moves = self.look_back(3)
        last = calculate_probabilities(last_moves) if last_moves else general
        return general, last

    def update_accuracy(self, move):
        general, last = self.current_probabilities()
        self.general_accuracy += log(general[move])
        self.last_move_accuracy += log(last[move])

    def best_move(self):
        general, last = self.current_probabilities()
        if self.last_move_accuracy >= self.general_accuracy:
            return choose_frequent(last)
        return choose_frequent(general)
        
    def look_back(self, n):
        past_moves = {"rock": 1, "paper": 1, "scissors": 1}
        i = 0
        if len(self.history) < n:
            return {}
        sub_array = self.history[-n:]
        while i + n < len(self.history):
            if (self.history[i: i+n] == sub_array):
                past_moves[self.history[i + n]] += 1
            i += 1
        return past_moves
