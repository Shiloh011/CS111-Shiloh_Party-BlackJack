class Hand:
  def __init__(self, name):
    self.name = name
    self.cards = []
    self.value = 0

  def add_card(self, card):
    self.cards.append(card)
    self.compute_value()

  def compute_value(self):
    d = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'J': 10, 'Q': 10, 'K': 10, 'A': 11}
    self.value = 0
    aces = 0
    for card in self.cards:
      rank = card.split()[1]
      self.value += d[rank]
      if rank == 'A': aces += 1

    while self.value > 21 and aces > 0:
      self.value -= 10
      aces -= 1

  def display(self):
    print(f"{self.name}: {' '.join(self.cards)} | Value: {self.value}")

