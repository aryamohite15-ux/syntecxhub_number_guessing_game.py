import random

best_score = None

while True:
    print("\n=== NUMBER GUESSING GAME ===")
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-200)")

    choice = input("Choose difficulty (1/2/3): ")

    if choice == "1":
        max_num = 50
    elif choice == "3":
        max_num = 200
    else:
        max_num = 100

    secret_number = random.randint(1, max_num)
    attempts = 0

    while True:
        try:
            guess = int(input(f"Enter your guess (1-{max_num}): "))
            attempts += 1

            if guess < secret_number:
                print("Too Low! Try a higher number.")
            elif guess > secret_number:
                print("Too High! Try a lower number.")
            else:
                print(f"\n🎉 Correct! You guessed the number in {attempts} attempts.")

                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("🏆 New Best Score!")

                print("Best Score:", best_score)
                break

        except ValueError:
            print("Please enter a valid number.")

    replay = input("\nPlay Again? (yes/no): ").lower()
    if replay != "yes":
        print("Thanks for playing!")
        break