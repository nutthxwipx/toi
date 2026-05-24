card = input()

rank = card[:-1]
suit = card[-1].upper()

if rank.upper() == 'A':
    rank_name = "Ace"
elif rank.upper() == 'J':
    rank_name = "Jack"
elif rank.upper() == 'Q':
    rank_name = "Queen"
elif rank.upper() == 'K':
    rank_name = "King"
else:
    rank_name = rank

if suit == 'D':
    suit_name = "Diamonds"
elif suit == 'H':
    suit_name = "Hearts"
elif suit == 'S':
    suit_name = "Spades"
elif suit == 'C':
    suit_name = "Clubs"

print(f"{rank_name} of {suit_name}")