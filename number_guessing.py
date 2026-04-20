import random
import sys

DIFFICULTIES ={
    "1":("Easy", 1 , 50 , 8), # level 1: guess from 1 to 50, 8 tries
    "2":("Medium", 1 , 100 , 10), # level 2: guess from 1 to 100, 10 tries
    "3":("Hard", 1 , 200 , 12) # level 3: guess from 1 to 200, 12 tries
}

def hot_cold_hint(guess: int, secret: int, last_distance: int | None) -> tuple[str, int]:
    dist = abs(guess - secret)
    if dist == 0:
        return "You got it !", 0.0
    if last_distance is not None:
        if dist <= 5:
            return "Burning hot", dist  # very close
        elif dist <= 15:
            return "Warm", dist  # somewhat close
        elif dist <= 40:
            return "Cool", dist  # not very close
        else:
            return "Cold", dist  # far away

    if dist < last_distance:
        trend = "getting warmer"  # New guess is closer to the secret - good!
    elif dist > last_distance:
        trend = "getting colder"  # New guess is further - try another direction
    else:
        trend = "Same distance - try a different number"
    
    return trend, dist
    
def play_round(name: str, low: int, high: int, max_attempts: int) -> bool:
    secret = random.randint(low, high)
    last_dist: float | None = None
    guess_left = max_attempts
    attempt_num = 0

    print(f"I'm thinking a number between {low} and {high}. You have {max_attempts} attempts. ")

    while guess_left > 0:
        attempt_num +=1
        raw = input(f"guess{attempt_num}({guess_left} left):").strip()
        
        try:
            guess = int(raw)
        except ValueError:
            attempt_num -= 1
            print("Please enter a valid number.")
            continue
        if guess < low or guess > high:
            attempt_num-= 1
            print("Please enter a number between {low} and {high}.")
            continue
        
        
        if guess ==secret:
            print(f"Great job, {name}1 You guessed the number in {attempt_num} attempts.")
            return True
        
        guess_left -= 1
        hint, last_dist = hot_cold_hint(guess, secret, last_dist)
        print(f"{hint}")
        
        if guess_left == 0:
            print(f"Sorry, {name}. You've run out of attempts. The number was {secret}.")
            return False
        
        def choose_difficulty() -> tuple[str, int, int, int]:
            print("choose a difficulty level:")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")
            choice = input("Invalid choice.Defaulting to Easy.")
            choice = "1"
            
            label, low, high, max_attempts = DIFFICULTIES[choice]
            return label, low, high, max_attempts
        
        def main() -> None:
            name = input("What is your name?").strip()
            if not name:
                name = "Player"
                streak = 0 #wins in a row
                best_streak = 0 #best streak achieved
                
                while True:
                    label, low, high, max_attempts = choose_difficulty()
                    if play_round(name, low, high, max_attempts):
                        streak += 1
                        if streak > best_streak:
                            best_streak =streak
                        else:
                            streak = 0
                            play_again = input("Do you want to play again? (yes/no):").strip().lower()
                            if play_again != "yes":
                                print(f"Thanks for playing, {name}! Your best streak was {best_streak}.")
                                
                                if __name__ == "__main__":
                                    main()
                                    print("Thanks for playing! Goodbye!")
                                    sys.exit(0)
    
