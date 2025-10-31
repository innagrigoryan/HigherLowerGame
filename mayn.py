import random
from game_data import data


def get_random_account():
    return random.choice(data)


def format_data(account):
    name  = account["name"]
    country  = account["country"]
    description = account["description"]
    return f"{name} {description} e, {country}ic"


def check_answer(guess, a_flw, b_flw):
    if a_flw > b_flw:
        if guess == "A":
            return True
        else:
            return False
    else:
        if guess == "B":
            return True
        else:
            return False
        

def game():
    score = 0
    continue_game = True
    account_1 = get_random_account()
    account_2 = get_random_account()


    while continue_game:
        account_1 = account_2
        account_2 = get_random_account()


        while account_1 == account_2:
            account_2 = get_random_account()

        print(f"compare A:  {format_data(account_1)}")
        print("VS")
        print(f"compare B: {format_data(account_2)}")


        guess = input("Who has more followers? Choose A/B  ")
        follower_count_1 = account_1["follower_count"]
        follower_count_2 = account_2["follower_count"]
        is_correct = check_answer(guess, follower_count_1, follower_count_2)


        if is_correct:
            score += 1
            print("Correct answer: ")
        else:
            continue_game = False
            print(f"wrong answer: Yout score is {score} ")

game()

    
