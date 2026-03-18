
import random

while True:
    choice = input("Roll the dice? (y/n) ").lower()
    print("first to reach 50 points wins!")

    if choice == "y":
        di1 = random.randint(1, 6)
        di2 = random.randint(1, 6) 

        print(f'you rolled: {di1}, {di2}')
        total = di1 + di2
        score += total

        print("points:", total)
        print("total score:", score)

    if score >= 50:
            print("Congratulations! You win!")
            break

    elif  choice == "n":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")