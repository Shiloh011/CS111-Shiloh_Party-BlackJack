import random

class Deck:
    def __init__(self):
        suits = ['♣', '♠', '♦', '♥']
        values = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
        self.cards = [f"{s} {v}" for s in suits for v in values]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()