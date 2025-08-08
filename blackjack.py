def card_value(card):
    if card in ['2', '3', '4', '5', '6']:
        return 1
    elif card in ['10', 'J', 'Q', 'K', 'A']:
        return -1
    elif card in ['7', '8', '9']:
        return 0
    else:
        raise ValueError(f"Unknown card: {card}")


def count(cards):
    count = 0
    for card in cards:
        count += card_value(card)
    return count


if __name__ == "__main__":
    print("Blackjack card counter. Enter cards as space-separated values (example: A 5 10 3 Q): ")
    running_count = 0
    while True:
        user_input = input("Cards dealt: ").strip().upper()
        if user_input in ('exit', 'quit', 'leave'):
            print("have fun gambling")
            break
        try:
            cards = user_input.split()
            running_count += count(cards)
            print(f"Running count: {running_count}")
        except Exception as e:
            print(f"Error: {e}")
