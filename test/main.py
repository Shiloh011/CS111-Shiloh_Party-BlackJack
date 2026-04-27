from deck import Deck
from hand import Hand
from game import place_bet, settle


def play_blackjack():
    balance = 100
    while balance > 0:
        bet = place_bet(balance)
        deck = Deck()
        player = Hand("Player")
        house = Hand("House")

        # Initial Deal
        for _ in range(2):
            player.add_card(deck.deal())
            house.add_card(deck.deal())

        house.display()
        player.display()

        result = None
        # Check Blackjack
        if player.value == 21:
            result = 'blackjack'
        elif house.value == 21:
            result = 'house_win'

        # Player Turn
        if not result:
            while player.value < 21:
                action = input("Hit or Stand? (h/s): ").lower()
                if action == 'h':
                    player.add_card(deck.deal())
                    player.display()
                else:
                    break
            if player.value > 21:
                print("Bust!")
                result = 'house_win'

        # House Turn
        if not result:
            while house.value < 17:
                house.add_card(deck.deal())
            house.display()
            if house.value > 21:
                print("House Bust!")
                result = 'player_win'
            elif house.value > player.value:
                result = 'house_win'
            elif house.value < player.value:
                result = 'player_win'
            else:
                result = 'tie'

        balance = settle(balance, bet, result)
        print(f"Result: {result} | New Balance: ${balance}\n")

        if balance <= 0:
            print("Game Over. You're broke!")
            break
        if input("Play again? (y/n): ") != 'y': break


if __name__ == "__main__":
    play_blackjack()
