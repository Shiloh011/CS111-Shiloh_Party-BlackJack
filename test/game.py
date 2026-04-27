from deck import Deck
from hand import Hand

def place_bet(balance):
    while True:
        try:
            bet = int(input(f"Balance ${balance}. Enter bet: "))
            if 0 < bet <= balance: return bet
        except ValueError: pass
        print("Invalid bet.")

def settle(balance, bet, result):
    if result == 'blackjack': return balance + int(bet * 1.5)
    if result == 'player_win': return balance + bet
    if result == 'house_win': return balance - bet
    return balance

def player_turn(deck, player):
  answer = input('hit or stand')
  while answer == 'y':
    deal_card(deck,player)
    print_hand('Player',player)

    if compute_hand(player) >21:
          print('Bust,house win')
          return True
    answer = input('hit or stand')
  return False

def house_turn(deck, house):
  while compute_hand(house)<17:
    deal_card(deck,house)
    print_hand('House',house)

    if compute_hand(house) >21:
          print('Bust,Player win')
          return True
  return False