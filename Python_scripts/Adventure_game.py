print("Welcome to Forest💀 adventure❗where survival is not granted!")

user_consent = input("Do you want to Play! Type 'Yes' to proceed or 'Q' to quit ")

while True:

    if user_consent == "Q":
        print("See you next time!")
        quit
    elif user_consent == "Yes":
        print("You have come to a round-about,Your decision might lead you out safely or otherwise")   
    else:
        print("Try again with the right answer next time!")
        break
    if user_consent == "Yes":
            q1 = input("Choose to go North, South, East or West ")
            if q1 == "North":
                q1 = input("choose to follow the forest road bridge or use zip lining to find the treasures. Type: 'Forest road or Zip lining' ")
                if q1 == "Forest road":
                        print("Lion attacked you. You lost blood and could not survive")
                elif q1 == "Zip lining":
                        print("The zip lining snapped midway. You could not survive.")
                else:
                        print("This road leads to Lions Den.")


            if q1 == "South":
                q1 = input("choose to use the road or board a boat to find the treasures.Type: 'Road or Boat ")
                if q1 == "Boat":
                        print("The river has crocodiles. They attacked you and you drowned")
                elif q1 == "Road":
                        q1 = input("Which path do want to follow? 'use tour guide Car or Walk' ")
                        if q1 == "Car":
                            print("You got tracked down by ranger. You were arrested in the jungle")
                        elif q1 == "Walk":
                            print("You met a lion. You were attacked to death")
                        else:
                            quit
                else:
                        print("This road leads to Lions Den.")
                    
            if q1 == "West":
                q1 = input("Choose to run or to walk passed the forest.Type: 'Walk to walk or Run to run' ")
                if q1 == "Walk":
                        print("The night caught up with you. You lost the treasurers")
                elif q1 == "Run":
                        q1 = input("You have come to the end of forest. However you are no on a wrong path. Type:'End to quit or Go back to restart' ")
                        if q1 == "End":
                            print("Treasure hunt ends here")
                        elif q1 == "Restart":
                            print("The night caught up with you. You got abducted in the forest")
                        else:
                            quit
                else:
                        print("This road leads Rangers' campsite.")
            
            if q1 == "East":
                q1 = input("You found the treasure road.Type 'servant or Toolbox' to Go alone with toolbox or Go with servant to proceed ")
                if q1 == "Servant":
                        print("The servant you trusted betrayed you and stole your treasure. Bad luck!")
                elif q1 == "Toolbox":
                        print("Congratulation❤✨🎃, You won")
                else:
                        print("You lost!")
    