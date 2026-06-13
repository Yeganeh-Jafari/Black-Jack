import random


def hit(cards, value):
    """
    give cards
    :param cards:
    :param value:
    :return:
    """
    chosen_card = random.choice(list(deck.keys()))
    cards.append(chosen_card)
    value.append(deck[chosen_card])


def ace_value(cards):
    while sum(cards) > 21 and 11 in cards:
        cards[cards.index(11)] = 1


def insurance(total, end_by_dealer_black_jack, dealer_value_to_check, player_wager):
    # how much user wants to bet on insurance
    insurance_bet = -1
    while insurance_bet == -1:
        try:
            insurance_bet = int(input("bank has an ace and insurance is open"
                                      " either place insurance bet or type 0 to pass: $"))
            if not -1 < insurance_bet <= player_wager / 2:
                insurance_bet = -1
                print(f"you can get insurance from 1 to {player_wager / 2}")
                continue
            else:
                print("insurance is closed")
        except ValueError:
            insurance_bet = -1
            print("invalid input")
            continue

    # check to see if user wins insurance

    if insurance_bet > 0:
        if sum(dealer_value_to_check) == 21:
            end_by_dealer_black_jack = 1
            total = total - player_wager + 2 * insurance_bet
            print(f"your insurance bet wins 2:1 that is {(2 * insurance_bet)}$ "
                  f"and your original bet is lost")
            print(f"your total cash is {total}$")

        elif sum(dealer_value_to_check) != 21:
            total -= insurance_bet
            print("bank doesn't have blackjack you lose your insurance bet")
            print(f"your total cash is {total}$")

    return total, end_by_dealer_black_jack


total_money = 20


# create a deck of cards
deck_value = (list(range(1, 11)) * 4)
for i in range(12):
    deck_value.append(10)
deck_value.sort()

for i in range(4):
    deck_value[i] = 11

deck_key = []
for i in range(1, 11):
    deck_key.append(f"{i} of clubs")
    deck_key.append(f"{i} of hearts")
    deck_key.append(f"{i} of spades")
    deck_key.append(f"{i} of diamonds")

deck_key.extend(("queen of hearts", "king of hearts", "jack of hearts",
                 "queen of spades", "king of spades", "jack of spades",
                 "queen of clubs", "king of clubs", "jack of clubs",
                 "queen of diamonds", "king of diamonds", "jack of diamonds"))

deck = dict(zip(deck_key, deck_value))

print("your total cash is 20$, you'll win if you make it to 50$ or higher")

while True:
    bust = 0
    if total_money >= 50:
        print("congrats you win")
        break
    if total_money <= 0:
        print("you're all out of money")
        break

    random.shuffle(list(deck.keys()))
    bank_deck = []
    bank_value = []
    user_deck = []
    user_value = []

    for i in range(2):
        hit(bank_deck, bank_value)
        hit(user_deck, user_value)
        ace_value(bank_value)
        ace_value(user_value)

    try:
        wager = int(input("how much you wanna bet? $"))
        if wager > total_money or wager <= 0:
            print(f"your total chips are only worth {total_money}$")
            continue
    except ValueError:
        print("invalid input")
        continue

    print(f"bank card: {bank_deck[0]}\nyour cards: {user_deck}")

    # ask for insurance

    if bank_value[0] == 1 or bank_value[0] == 11:
        total_money, bust = insurance(total_money, bust, bank_value, wager)

    # user playing

    while bust == 0:
        if sum(user_value) > 21:
            total_money -= wager
            print("your total is more than 21, you lose")
            print(f"your total cash is {total_money}$")
            bust = 1
            break
        hit_stand = input("hit or stand? ").lower()
        if hit_stand not in ["hit", "stand"]:
            print('please type "hit" or "stand"')
            continue

        if hit_stand == "hit":
            hit(user_deck, user_value)
            ace_value(user_value)
            print(f"your cards: {user_deck}\nsum of your cards so far: {sum(user_value)}")
        elif hit_stand == "stand":
            break

    # bank playing

    while bust == 0:
        if sum(bank_value) > 21:
            total_money += wager
            bust = 1
            print("bank's total is more than 21, bank loses")
            print(f"bank cards: {bank_deck}\nyour cards: {user_deck}")
            print(f"your total cash is {total_money}$")
            break
        elif sum(bank_value) >= 17:
            break
        else:
            hit(bank_deck, bank_value)
            ace_value(bank_value)

    # compare in case no one busts

    if bust == 0:
        print(f"bank cards: {bank_deck}\nyour cards: {user_deck}")
        print(f"sum of bank: {sum(bank_value)}\nsum of your cards: {sum(user_value)}")
        # compare cards
        if sum(user_value) > sum(bank_value):
            total_money += wager
            print("your sum is closer to 21, you win")
            print(f"your total cash is {total_money}$")
        elif sum(user_value) == sum(bank_value):
            print("draw")
        else:
            total_money -= wager
            print("bank's total is closer to 21, bank wins")
            print(f"your total cash is {total_money}$")
