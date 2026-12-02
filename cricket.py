# WELCOME TO CRICKET GAME

import random
import time

sleep_time = 1


# DECIDING VENUE FOR THE MATCH


def venue():
    print("===== VENUE FOR TODAY'S MATCH =====\n")
    venues = ["Wankhede", "Melbourne", "Lords", "Cape town", "Eden Gardens", "Sydney"]
    venue = random.choice(venues)
    time.sleep(sleep_time)
    print(f"Venue for today's match is : {venue}\n")
    return venue


# PITCH TYPE FOR THE MATCH


def pitch():
    print("===== PITCH CONDITIONS FOR TODAY'S MATCH =====\n")
    pitch_conditions = [
        "On Greener Side , A Bit of Help For Fast Bowlers",
        "Dry Pitch With Some Cracks , Good For Spinners",
        "Flat wicket Great for Batting , Usually High Scoring",
    ]
    pitch_condition = random.choice(pitch_conditions)
    time.sleep(sleep_time)
    print(f"Pitch Conditions for Today's Match : {pitch_condition}\n")
    return pitch_condition


# WELCOME FOR THE PLAYER


def welcome():
    time.sleep(sleep_time)
    print("=" * 50)
    print("    HELLO AND WELCOME TO THE GAME OF CRICKET     ")
    print("=" * 50 + "\n")


# TOSS MECHANISM


def toss():
    options = ["h", "t"]
    choice = ["bat", "bowl"]
    while True:
        player = input("What's your call ( head [h] or tail [t] ) : ").lower()
        if player in options:
            break
        else:
            print("Abey thik se call karle ! ")

    coin_fell = random.choice(options)
    print("Player's call : ", player)
    print("Coin fell     : ", coin_fell)

    if player == coin_fell:
        print("Player won the toss !! ")
        while True:
            role_player = input("Want to bat first or bowl first ? : ").lower()

            if role_player in choice:
                print(f"Player choose to {role_player} first ! ")
                return role_player
                break
            else:
                print("Dhang se chun le !")

    else:
        print("Computer won the toss !!")
        role_Computer = random.choice(choice)
        print(f"Computer choose to {role_Computer} first ! ")

        if role_Computer == "bat":
            return "bowl"
        else:
            return "bat"


# CHEKING FOR THE VALID INPUT BY THE USER ACCORDING TO THE CHOOSEN FORMAT


def valid_input(prompt, max_limit):

    while True:
        user_input = input(prompt).strip()

        if not user_input.isdigit():
            print(f"Please enter a valid whole number between 1 to {max_limit}")
            continue
        num = int(user_input)

        if 1 <= num <= max_limit:
            return num
        print(f"Out of range! Enter a number between 1 and {max_limit}.")


# INNINGS OF BOTH PLAYER AND COMPUTER


def play_innings(batting_team, bowling_team, max_limit, target=None):
    score = 0
    balls = 0
    bowlers_pool = list(range(1, max_limit + 1))
    streak_score = 0
    last_num = None
    weighed_pool = 3

    # HANDLES INPUT BASED ON WHO IS BATTING

    while True:
        if batting_team == "player":
            p_num = int(
                valid_input(
                    f"Enter your choice of number ( 1 to {max_limit} ) : ", max_limit
                )
            )
            c_num = random.choice(bowlers_pool)

            if p_num == last_num:
                streak_score += 1
            else:
                streak_score = 1
                last_num = p_num

            extended_pool = streak_score * weighed_pool
            bowlers_pool.extend([p_num] * extended_pool)
            print(f"You played : {p_num} | Computer bowled : {c_num}")
            batsman_num, bowler_num = p_num, c_num
        else:
            p_num = int(
                valid_input(
                    f"Enter the number you want to bowl ( 1 to {max_limit} ) : ",
                    max_limit,
                )
            )
            c_num = random.randint(1, max_limit)
            print(f"You bowled : {p_num} | Computer played : {c_num}")
            batsman_num, bowler_num = c_num, p_num

        balls += 1

        if batsman_num == bowler_num:
            print(f"\n{batting_team} is Out !! ")
            print(f"Inings total {score} runs in {balls} balls\n")
            return score

        else:
            score += batsman_num
            print(f"Batsmen has scored {score} runs in {balls} balls")

            if target is not None and score >= target:
                print(
                    f"{batting_team} has chased the target of {target} in {balls} balls"
                )
                return score


# --- MAIN GAME EXECUTION-----

welcome()
venue()
pitch()

# run toss

player_role = toss()

# select format

while True:
    limit = input(
        "Tell us the format you want to play 6 for ( 1 to 6 ) and 10 for ( 1 to 10 ) : "
    ).strip()
    if limit.isdigit():
        max_limit = int(limit)
        if max_limit in (6, 10):
            break
    print("\nOut of range! Please choose either 6 or 10.\n")

# FIRST INNINGS :

if player_role == "bat":
    print("\n-----INNINGS 1 : YOU ARE BATTING FIRST-----")
    score1 = play_innings("player", "Computer", max_limit)
    chasing_team = "Computer"
    defending_team = "player"

else:
    print("\n----INNINGS 1 : YOU ARE BOWLING FIRST-----")
    score1 = play_innings("Computer", "player", max_limit)
    chasing_team = "player"
    defending_team = "Computer"

# TARGET SETUP

target = score1 + 1
print("=" * 30)
print(f"Target for {chasing_team} is {target} runs\n")
print("=" * 30 + "\n")

# SECOND INNINGS :

print(f"----{chasing_team} is chasing target : {target} runs-----")
score2 = play_innings(chasing_team, defending_team, max_limit, target=target)

print("=" * 30)
print("         MATCH RESULT         ")
print("=" * 30)

# RESULT

if score2 >= target:
    print(f"🏆 {chasing_team} won the chase!")
elif score2 == score1:
    print("🤝 It's a Tie!")
else:
    runs_diff = score1 - score2
    print(f"🏆 {defending_team} won by {runs_diff} runs!")
