import random 

start_point = input("Please place your stake ")

if start_point.isdigit():
    start_point = int(start_point)

    if start_point <= 0:
        print("Enter value above zero")
        quit()
else:
    print("Please type a number next time!")
    quit()

correct_score = random.randint(0,start_point)
attempts = 0

while True:
    attempts += 1
    user_prediction = input("Enter a number ")
    if user_prediction.isdigit():
        user_prediction = int(user_prediction)
    else:
        print("To try again enter a digit")
        continue
    if user_prediction == correct_score:
        print("You won")
        break
    else:
        if user_prediction > correct_score:
            print("The correct score is a value below your prediction")
        else:
            print("The correct score is a value above your prediction")
print("You have won after making", attempts,"attempts")
