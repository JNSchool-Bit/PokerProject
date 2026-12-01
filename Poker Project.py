balance = 1410

yes = ("yes", "y", "yeah", "yea", "ok", "sure")
no = ("no", "n", "nah", "nope")

start_game = False

print("Welcome to the game of Poker: Texas Hold'em!")

# Ask if the player understands the rules

while True:
    answer = input("Do you know how to play Texas Hold'em? ").strip().lower()

    if answer in yes:
        print("Great! You already know the rules.")
        break

    elif answer in no:
        print("""
Here are the basic rules of Texas Hold'em!

SETUP AND BLINDS
- The game has 1 human player and 1-3 computer bots.
- Each player starts with 1410 chips.
- The small blind is 5 chips, and the big blind is 10.
- The dealer button moves clockwise after every hand.
- With 3-4 players, the two players left of the dealer
  post the small and big blinds.
- With 2 players, the dealer posts the small blind.

HOW A HAND WORKS
1. PRE-FLOP: Each player receives 2 private cards.
   The first betting round takes place.
2. FLOP: The dealer burns 1 card and reveals
   3 community cards, followed by betting.
3. TURN: The dealer burns 1 card and reveals
   1 more community card, followed by betting.
4. RIVER: The dealer burns 1 card and reveals
   the final community card, followed by betting.
5. SHOWDOWN: Remaining players compare their best
   5-card hands. The strongest hand wins the pot.
   If everyone else folds, the last player wins.

BETTING ACTIONS
- CHECK: Continue without betting when allowed.
- BET: Place the first wager of a betting round.
- CALL: Match the current bet.
- RAISE: Increase the current bet.
- FOLD: Give up your hand.

HAND RANKINGS (Strongest to Weakest)
1. Royal Flush
2. Straight Flush
3. Four of a Kind
4. Full House
5. Flush
6. Straight
7. Three of a Kind
8. Two Pair
9. One Pair
10. High Card
""")

        # Check if the player understands after reading
        while True:
            answer = input("Do you understand the rules now? ").strip().lower()

            if answer in yes:
                print("Great! Let's continue.")
                break

            elif answer in no:
                print("Please review the game manual before playing.")
                break

            else:
                print("Invalid response. Please enter yes or no.")

        break

    else:
        print("Invalid response. Please enter yes or no.")


# Ask if the player wants to start

if answer in yes:

    while True:
        ready = input("Are you ready to start the game? ").strip().lower()

        if ready in yes:
            print("Starting Texas Hold'em!")
            start_game = True
            break

        elif ready in no:
            print("No problem! Come back when you're ready.")
            break

        else:
            print("Invalid response. Please enter yes or no.")


# Begin the actual game

if start_game:
    print("Your starting balance is:", balance)
    print("Preparing the poker table...")

    # The actual poker game will go here

# PLAYER SETUP

print("\n--- PLAYER SETUP ---")

# Ask for the human player's name
while True:
    player_name = input("Enter your name: ").strip()

    if player_name != "":
        break
    else:
        print("Please enter a valid name.")


# Ask how many bots the player wants
while True:
    bot_count = input(
        "How many bots would you like to play against? (1-3): "
    ).strip()

    if bot_count == "1" or bot_count == "2" or bot_count == "3":
        bot_count = int(bot_count)
        break
    else:
        print("Invalid response. Please enter 1, 2, or 3.")


# Create a list to store all players
players = []

# Create the human player
human = {
    "name": player_name,
    "balance": 1410,
    "hand": [],
    "folded": False,
    "bot": False
}

# Add the human to the players list
players.append(human)


# Create the computer-controlled players
for i in range(bot_count):

    bot = {
        "name": "Bot " + str(i + 1),
        "balance": 1410,
        "hand": [],
        "folded": False,
        "bot": True
    }

    players.append(bot)


# Display all players at the table
print("\n--- PLAYERS AT THE TABLE ---")

for player in players:
    print(player["name"], "-", player["balance"], "chips")

print("\nThere are", len(players), "players at the table.")
print("You will be playing against", bot_count, "bot(s).")

print("\nPlayer setup complete!")

#  DEALER AND BLIND POSITIONS

import random
from itertools import combinations

# REUSABLE BETTING FUNCTION

def next_active_player(players, position):
    next_position = (position + 1) % len(players)

    while players[next_position]["balance"] == 0:
        next_position = (next_position + 1) % len(players)

    return next_position

def betting_round(players, pot, first_position, round_name, community_cards):

    print("\n---", round_name, "BETTING ---")
    input("Press Enter to begin betting...")

    highest_bet = 0

    for player in players:
        if player["current_bet"] > highest_bet:
            highest_bet = player["current_bet"]

    position = first_position
    pending = []

    for i in range(len(players)):
        if not players[i]["folded"] and not players[i]["all_in"]:
            pending.append(i)

    while len(pending) > 0:

        remaining = 0

        for player in players:
            if not player["folded"]:
                remaining += 1

        if remaining == 1:
            break

        if position not in pending:
            position = (position + 1) % len(players)
            continue

        player = players[position]
        to_call = highest_bet - player["current_bet"]

        print("\nIt is", player["name"] + "'s turn.")

        # BOT DECISION
        if player["bot"]:

            if to_call == 0:
                action = "check"

            elif player["balance"] < to_call:
                action = "fold"

            else:
                choice = random.randrange(5)

                if choice == 0:
                    action = "fold"
                else:
                    action = "call"

            print(player["name"], "chooses to", action)

        # HUMAN DECISION
        else:

            print("\nYour balance:", player["balance"])
            print("Current pot:", pot)

            # Remind the human player of their private cards
            print("\n--- YOUR CARDS ---")

            for card in player["hand"]:
                print(card)

            print("\nCommunity Cards:")

            if len(community_cards) == 0:
                print("No community cards revealed yet.")

            else:
                for card in community_cards:
                    print(card)

            print("Highest bet:", highest_bet)
            print("Your contribution:", player["current_bet"])
            print("Amount to call:", to_call)

            while True:

                if to_call == 0:
                    print("\nOptions: Check (K), Raise (R), Fold (F)")
                else:
                    print("\nOptions: Call (C), Raise (R), Fold (F)")

                action = input("What would you like to do? ").strip().lower()

                if action == "r":
                    action = "raise"

                elif action == "f":
                    action = "fold"

                elif action == "c":
                    action = "call"

                elif action == "k":
                    action = "check"

                if action == "fold":
                    break

                elif action == "check" and to_call == 0:
                    break

                elif action == "call" and to_call > 0:
                    if player["balance"] >= to_call:
                        break
                    else:
                        print("You cannot afford to call.")

                elif action == "raise":

                    minimum_raise = highest_bet + 10
                    print("Minimum raise-to amount:", minimum_raise)

                    while True:
                        amount = input("Raise total bet to: ").strip()

                        if amount.isdigit():
                            raise_to = int(amount)
                            raise_cost = raise_to - player["current_bet"]

                            if raise_to < minimum_raise:
                                print("Your raise is too small.")

                            elif raise_cost > player["balance"]:
                                print("Not enough chips.")

                            else:
                                break

                        else:
                            print("Please enter a whole number.")

                    break

                else:
                    print("Invalid action. Try again.")

        # APPLY ACTION

        if action == "fold":
            player["folded"] = True
            print(player["name"], "folds.")

        elif action == "check":
            print(player["name"], "checks.")

        elif action == "call":
            player["balance"] -= to_call
            player["current_bet"] += to_call
            pot += to_call

            print(player["name"], "calls", to_call, "chips.")

        elif action == "raise":
            player["balance"] -= raise_cost
            player["current_bet"] += raise_cost
            pot += raise_cost

            highest_bet = player["current_bet"]

            print(player["name"], "raises to", highest_bet, "chips.")

            pending = []

            for i in range(len(players)):
                if i != position:
                    if not players[i]["folded"] and not players[i]["all_in"]:
                        pending.append(i)

        if position in pending:
            pending.remove(position)

        position = (position + 1) % len(players)

    print("\n---", round_name, "BETTING FINISHED ---")
    print("Current pot:", pot, "chips")

    return pot

print("\n--- DEALER SETUP ---")

# Randomly select the first dealer
dealer = random.randrange(len(players))

print("The dealer is:", players[dealer]["name"])

while True:
    # Determine small blind and big blind positions
    active_count = 0
    for player in players:
        if player["balance"] > 0:
            active_count += 1

    if active_count == 2:
        # Heads-up: the dealer posts the small blind.
        small_blind = dealer
        big_blind = next_active_player(players, dealer)
    else:
        small_blind = next_active_player(players, dealer)
        big_blind = next_active_player(players, small_blind)

    # Display the results
    print("\n--- TABLE POSITIONS ---")
    print("Dealer:", players[dealer]["name"])
    print("Small Blind:", players[small_blind]["name"], "- 5 chips")
    print("Big Blind:", players[big_blind]["name"], "- 10 chips")

    print("\nDealer setup complete!")

    # CREATE AND SHUFFLE THE DECK

    print("\n--- PREPARING THE DECK ---")

    # Create the four suits and thirteen ranks
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
             "Jack", "Queen", "King", "Ace"]

    # Create an empty deck
    deck = []

    # Generate every possible card
    for suit in suits:
        for rank in ranks:
            card = rank + " of " + suit
            deck.append(card)

    # Shuffle the deck
    random.shuffle(deck)

    # Display confirmation
    print("The deck has been created and shuffled.")
    print("Number of cards:", len(deck))

    print("\nDeck preparation complete!")

    print("\nThe deck has been shuffled.")
    input("Press Enter to begin the hand...")

    # RESET THE TABLE

    print("\n--- STARTING A NEW HAND ---")

    pot = 0
    community_cards = []

    # Reset each player's information for the new hand
    for player in players:
        player["hand"] = []
        player["folded"] = player["balance"] == 0
        player["current_bet"] = 0
        player["all_in"] = False

    print("The table has been prepared.")

    print("\nThe table is ready.")
    input("Press Enter to post the blinds...")

    # COLLECT THE BLINDS

    print("\n--- POSTING BLINDS ---")

    # Small blind = 5 chips
    small_amount = min(5, players[small_blind]["balance"])

    players[small_blind]["balance"] -= small_amount
    players[small_blind]["current_bet"] = small_amount
    pot += small_amount

    print(players[small_blind]["name"], "posts", small_amount, "chips (Small Blind).")


    # Big blind = 10 chips
    big_amount = min(10, players[big_blind]["balance"])

    players[big_blind]["balance"] -= big_amount
    players[big_blind]["current_bet"] = big_amount
    pot += big_amount

    print(players[big_blind]["name"], "posts", big_amount, "chips (Big Blind).")


    # Mark players who have no chips left to bet
    for player in players:
        if player["balance"] == 0:
            player["all_in"] = True

    print("\nCurrent pot:", pot, "chips")

    print("\nThe blinds have been posted.")
    print("Current pot:", pot, "chips")
    input("Press Enter to deal the cards...")

    # DEAL PRIVATE CARDS

    print("\n--- DEALING CARDS ---")

    # Deal clockwise, beginning left of the dealer
    first_player = (dealer + 1) % len(players)

    # Deal one card at a time, twice around the table
    for round_number in range(2):
        for i in range(len(players)):

            position = (first_player + i) % len(players)

            if not players[position]["folded"]:
                card = deck.pop()
                players[position]["hand"].append(card)

    print("Two private cards have been dealt to each player.")


    print("\nEveryone has received their two private cards.")
    input("Press Enter to look at your hand...")

    # Show the human player's cards only
    print("\n--- YOUR HAND ---")

    for card in human["hand"]:
        print(card)

    print("\nTake a moment to review your cards.")
    input("Press Enter to continue to pre-flop betting...")

    # Display the table's current information
    print("\n--- TABLE STATUS ---")

    for player in players:
        print(player["name"], "-", player["balance"], "chips")

    print("\nCurrent pot:", pot, "chips")
    print("Cards remaining in deck:", len(deck))

    print("\nReady for pre-flop betting!")

    # PRE-FLOP BETTING

    print("\n--- PRE-FLOP BETTING ---")
    input("Press Enter to begin betting...")

    # Find the highest bet already placed (the blinds)
    highest_bet = 0

    for player in players:
        if player["current_bet"] > highest_bet:
            highest_bet = player["current_bet"]


    # Betting starts immediately after the big blind
    position = (big_blind + 1) % len(players)

    # Track which players still need to take action
    pending = []

    for i in range(len(players)):
        if not players[i]["folded"] and not players[i]["all_in"]:
            pending.append(i)


    # Continue until everyone has responded
    while len(pending) > 0:

        # Check how many players remain in the hand
        remaining = 0

        for player in players:
            if not player["folded"]:
                remaining += 1

        if remaining == 1:
            print("\nEveryone else has folded!")
            break

        # Skip players who don't need another turn
        if position not in pending:
            position = (position + 1) % len(players)
            continue

        player = players[position]

        # Calculate how much this player owes
        to_call = highest_bet - player["current_bet"]

        print("\nIt is", player["name"] + "'s turn.")


        # BOT DECISION
        if player["bot"]:

            # Temporary simple AI
            if to_call == 0:
                action = "check"

            elif player["balance"] < to_call:
                action = "fold"

            else:
                choice = random.randrange(5)

                if choice == 0:
                    action = "fold"
                else:
                    action = "call"

            print(player["name"], "chooses to", action)


        # HUMAN DECISION
        else:
            print("\nYour balance:", player["balance"])
            print("Current pot:", pot)

            # Remind the human player of their private cards
            print("\n--- YOUR CARDS ---")

            for card in player["hand"]:
                print(card)

            print("\nCommunity Cards:")

            if len(community_cards) == 0:
                print("No community cards revealed yet.")

            else:
                for card in community_cards:
                    print(card)

            print("Highest bet:", highest_bet)
            print("Your contribution:", player["current_bet"])
            print("Amount to call:", to_call)

            while True:

                if to_call == 0:
                    print("\nOptions: Check (K), Raise (R), Fold (F)")
                else:
                    print("\nOptions: Call (C), Raise (R), Fold (F)")

                action = input("What would you like to do? ").strip().lower()

                # Convert abbreviations into full commands
                if action == "c":
                    action = "call"
                elif action == "r":
                    action = "raise"
                elif action == "f":
                    action = "fold"
                elif action == "k":
                    action = "check"

                # Validate the selected action
                if action == "fold":
                    break

                elif action == "check" and to_call == 0:
                    break

                elif action == "call" and to_call > 0:
                    if player["balance"] >= to_call:
                        break
                    else:
                        print("You cannot afford to call. Please fold.")

                elif action == "raise":

                    # Minimum raise is 10 chips above the highest bet
                    minimum_raise = highest_bet + 10

                    print("Current highest bet:", highest_bet)
                    print("Minimum total bet after raising:", minimum_raise)

                    while True:

                        amount = input("What total amount would you like to raise to? ").strip()

                        # Check if the amount is a whole number
                        if amount.isdigit():

                            raise_to = int(amount)

                            # Calculate additional chips required
                            raise_cost = raise_to - player["current_bet"]

                            if raise_to < minimum_raise:
                                print("Your raise must be at least", minimum_raise, "chips in total.")

                            elif raise_cost > player["balance"]:
                                print("You do not have enough chips for that raise.")

                            else:
                                break

                        else:
                            print("Please enter a valid whole number.")

                    break

                else:
                    print("Invalid action. Please try again.")

        # APPLY THE CHOSEN ACTION

        if action == "fold":
            player["folded"] = True
            print(player["name"], "folds.")


        elif action == "check":
            print(player["name"], "checks.")


        elif action == "call":
            player["balance"] -= to_call
            player["current_bet"] += to_call
            pot += to_call

            print(player["name"], "calls", to_call, "chips.")




        elif action == "raise":

            # raise_cost was already calculated from the player's input

            player["balance"] -= raise_cost

            player["current_bet"] += raise_cost

            pot += raise_cost

            highest_bet = player["current_bet"]

            print(player["name"], "raises to", highest_bet, "chips.")

            # Everyone else must respond to the new bet

            pending = []

            for i in range(len(players)):

                if i != position:

                    if not players[i]["folded"] and not players[i]["all_in"]:
                        pending.append(i)

        # Player has finished their action
        if position in pending:
            pending.remove(position)

        # Move clockwise to the next player
        position = (position + 1) % len(players)


    print("\n--- PRE-FLOP BETTING FINISHED ---")
    print("Current pot:", pot, "chips")

    for player in players:
        if player["folded"]:
            print(player["name"], "- Folded")
        else:
            print(player["name"], "-", player["balance"], "chips")

    # CHECK IF THE HAND IS OVER

    print("\n--- CHECKING REMAINING PLAYERS ---")

    remaining_players = []

    for player in players:
        if not player["folded"]:
            remaining_players.append(player)

    hand_over = False

    if len(remaining_players) == 1:

        winner = remaining_players[0]

        print("\nEveryone else has folded!")
        print(winner["name"], "wins", pot, "chips!")

        winner["balance"] += pot
        pot = 0

        hand_over = True

    else:
        print(len(remaining_players), "players remain in the hand.")
        print("We're moving to the flop!")


    # DEAL THE FLOP

    if not hand_over:

        input("\nPress Enter to reveal the flop...")

        print("\n--- THE FLOP ---")

        # Dealer burns the top card
        burned_card = deck.pop()

        # Deal 3 community cards
        for i in range(3):
            card = deck.pop()
            community_cards.append(card)

        print("The dealer burns one card and reveals the flop!")

        print("\nCommunity Cards:")

        for card in community_cards:
            print(card)

        print("\nCurrent pot:", pot, "chips")
        print("Cards remaining in deck:", len(deck))

        input("\nPress Enter to continue...")

        # FLOP BETTING

        print("\n--- PREPARING FLOP BETTING ---")

        # Reset each player's bet for the new betting round
        for player in players:
            player["current_bet"] = 0

        # First position clockwise from the dealer
        first_position = (dealer + 1) % len(players)

        # Run the same betting function for the flop
        pot = betting_round(players, pot, first_position, "FLOP", community_cards)


        # CHECK IF THE HAND IS OVER AFTER THE FLOP

        remaining_players = []

        for player in players:
            if not player["folded"]:
                remaining_players.append(player)

        if len(remaining_players) == 1:

            winner = remaining_players[0]

            print("\nEveryone else has folded!")
            print(winner["name"], "wins", pot, "chips!")

            winner["balance"] += pot
            pot = 0
            hand_over = True

        else:
            print("\nFlop betting is complete.")
            print(len(remaining_players), "players remain.")
            print("Current pot:", pot, "chips")

    # DEAL THE TURN

    if not hand_over:

        input("\nPress Enter to reveal the turn...")

        print("\n--- THE TURN ---")

        # Burn one card
        deck.pop()

        # Deal one community card
        card = deck.pop()
        community_cards.append(card)

        print("The dealer burns one card and reveals the turn!")

        print("\nCommunity Cards:")
        for card in community_cards:
            print(card)

        print("\nCurrent pot:", pot)

        # Reset bets for the new round
        for player in players:
            player["current_bet"] = 0

        # Start betting clockwise from the dealer
        first_position = (dealer + 1) % len(players)

        pot = betting_round(players, pot, first_position, "TURN", community_cards)

        # Check if only one player remains
        remaining_players = []

        for player in players:
            if not player["folded"]:
                remaining_players.append(player)

        if len(remaining_players) == 1:
            winner = remaining_players[0]

            print(winner["name"], "wins", pot, "chips!")

            winner["balance"] += pot
            pot = 0
            hand_over = True

    # DEAL THE RIVER

    if not hand_over:

        input("\nPress Enter to reveal the river...")

        print("\n--- THE RIVER ---")

        # Burn one card
        deck.pop()

        # Deal the final community card
        card = deck.pop()
        community_cards.append(card)

        print("The dealer burns one card and reveals the river!")

        print("\nCommunity Cards:")
        for card in community_cards:
            print(card)

        print("\nCurrent pot:", pot)

        # Reset bets for the final round
        for player in players:
            player["current_bet"] = 0

        # Start final betting round
        first_position = (dealer + 1) % len(players)

        pot = betting_round(players, pot, first_position, "RIVER", community_cards)

        # Check whether everyone except one player folded
        remaining_players = []

        for player in players:
            if not player["folded"]:
                remaining_players.append(player)

        if len(remaining_players) == 1:
            winner = remaining_players[0]

            print(winner["name"], "wins", pot, "chips!")

            winner["balance"] += pot
            pot = 0
            hand_over = True

    # POKER HAND EVALUATION

    def score_five_cards(cards):

        rank_names = ["2", "3", "4", "5", "6", "7", "8",
                      "9", "10", "Jack", "Queen", "King", "Ace"]

        values = []
        suits = []

        # Separate ranks and suits
        for card in cards:
            parts = card.split(" of ")
            values.append(rank_names.index(parts[0]) + 2)
            suits.append(parts[1])

        values.sort(reverse=True)

        # Count how many times each rank appears
        counts = {}

        for value in values:
            if value not in counts:
                counts[value] = 0

            counts[value] += 1

        # Organize groups by quantity, then rank
        groups = []

        for value in counts:
            groups.append((counts[value], value))

        groups.sort(reverse=True)

        # Check for flush
        flush = True

        for suit in suits:
            if suit != suits[0]:
                flush = False

        # Check for straight
        unique_values = set(values)

        # Allow Ace to count as 1
        if 14 in unique_values:
            unique_values.add(1)

        straight_high = 0

        for high in range(14, 4, -1):
            found = 0

            for value in range(high - 4, high + 1):
                if value in unique_values:
                    found += 1

            if found == 5:
                straight_high = high
                break

        # Return hand category and tiebreaker values

        if flush and straight_high > 0:
            return (8, straight_high)

        elif groups[0][0] == 4:
            return (7, groups[0][1], groups[1][1])

        elif groups[0][0] == 3 and groups[1][0] == 2:
            return (6, groups[0][1], groups[1][1])

        elif flush:
            return (5,) + tuple(values)

        elif straight_high > 0:
            return (4, straight_high)

        elif groups[0][0] == 3:
            return (3, groups[0][1], groups[1][1], groups[2][1])

        elif groups[0][0] == 2 and groups[1][0] == 2:
            return (2, groups[0][1], groups[1][1], groups[2][1])

        elif groups[0][0] == 2:
            return (1, groups[0][1], groups[1][1],
                    groups[2][1], groups[3][1])

        else:
            return (0,) + tuple(values)


    # Find the strongest 5-card hand from 7 cards

    def best_poker_hand(cards):

        best_score = (-1,)

        for five_cards in combinations(cards, 5):

            score = score_five_cards(five_cards)

            if score > best_score:
                best_score = score

        return best_score

    # SHOWDOWN

    if not hand_over:

        input("\nPress Enter to begin the showdown...")

        print("\n--- SHOWDOWN ---")

        hand_names = [
            "High Card",
            "One Pair",
            "Two Pair",
            "Three of a Kind",
            "Straight",
            "Flush",
            "Full House",
            "Four of a Kind",
            "Straight Flush"
        ]

        best_score = (-1,)
        winners = []

        for player in players:

            if not player["folded"]:

                # Combine private and community cards
                available_cards = player["hand"] + community_cards

                # Find the strongest possible hand
                score = best_poker_hand(available_cards)

                print("\n", player["name"])
                print("Private cards:", player["hand"])
                print("Hand:", hand_names[score[0]])

                if score > best_score:
                    best_score = score
                    winners = [player]

                elif score == best_score:
                    winners.append(player)

        # Award the pot
        print("\n--- HAND RESULTS ---")

        if len(winners) == 1:

            winner = winners[0]

            print(winner["name"], "wins", pot, "chips!")

            winner["balance"] += pot

        else:

            print("The hand is tied!")

            share = pot // len(winners)
            remainder = pot % len(winners)

            for i in range(len(winners)):

                award = share

                # Distribute leftover indivisible chips
                if i < remainder:
                    award += 1

                winners[i]["balance"] += award

                print(winners[i]["name"], "receives", award, "chips.")

        pot = 0
        hand_over = True


    # DISPLAY FINAL BALANCES

    if hand_over:

        print("\n--- END OF HAND ---")

        for player in players:
            print(player["name"], "-", player["balance"], "chips")

        input("\nThe hand is complete! Press enter to continue...")

    # CHECK WHICH PLAYERS REMAIN IN THE GAME

    print("\n--- PLAYER ELIMINATION CHECK ---")

    active_players = []

    for player in players:

        if player["balance"] > 0:
            active_players.append(player)

        else:
            print(player["name"], "has been eliminated!")

    print("\nPlayers remaining:", len(active_players))

    # CHECK IF THE GAME IS OVER

    human_alive = False
    bots_remaining = 0

    for player in players:

        if player["bot"] == False and player["balance"] > 0:
            human_alive = True

        elif player["bot"] == True and player["balance"] > 0:
            bots_remaining += 1

    if human_alive == False:

        print("\nGAME OVER!")
        print("You have run out of chips!")

    elif bots_remaining == 0:

        print("\nCONGRATULATIONS!")
        print("You have eliminated all the bots!")
        print("You win the game!")

    else:

        print("\nThe game will continue!")
        print("Bots remaining:", bots_remaining)

        # ROTATE THE DEALER CLOCKWISE

        dealer = (dealer + 1) % len(players)

        # Skip players who have been eliminated
        while players[dealer]["balance"] == 0:

            dealer = (dealer + 1) % len(players)

        print("\nThe dealer button moves to:", players[dealer]["name"])
        input("\nPress Enter to continue...")
    if not human_alive or bots_remaining == 0:
        break