import random

user_wins = 0
computer_wins = 0
ties = 0

options = ["scissors","rocks","papers"]

while True:
    user_input = input("Type scissors, rocks, papers or q to quit ").lower()
    if user_input == "q":
        break
    if user_input not in options:
        continue

    #computer wins options
    #scissors:0 rocks:1 papers: 2
    random_number = random.randint(0,2)
    computer_pick = options[random_number]

    if user_input == "scissors" and computer_pick == "papers":
        print("You won")
        user_wins += 1

    elif user_input == "rocks" and computer_pick == "scissors":
        print("You won")
        user_wins += 1
    elif user_input == "papers" and computer_pick =="rocks":
        print("You won")
        user_wins +=1
    elif user_input == computer_pick:
            print("It's a tie")
            ties += 1
    else:
         print("computer wins")
         computer_wins += 1

print("You won",user_wins,"times","ties made:",ties,"while the computer won",computer_wins,"times.")
print("Goodbye!")

