print("Welcome to learning Data Science hub")
playing = input("Do you want to learn Data Science? Yes or No ")

if playing == "yes":
    quit
print("Ok lets dissect this together!")  

score = 0

answer = input("What is data science? ")
if answer.lower() == "using data to find patterns, answer questions and make better decisions":
    print("correct")
    score += 1
else:
    print("incorrect. The right answer is using data to find patters, answer questions and make better decisions .")
    

answer = input("What does data scientists do? ")
if answer.lower() == "They clean messy data, analyze it, and explain what it means in a simple way":
    print("correct")
    score += 1
else:
    print("incorrect. The right answer is they clean messy data, analyze it, and explain what it means in a simple way.")
    

answer = input("What is a pattern in data? ")
if answer.lower() == "repeated trend":
    print("correct")
    score += 1
else:
    print("incorrect. The right answer is repeated trend.")
    

answer = input("What is a graph? ")
if answer.lower() == "A picture that helps you see data clearly":
    print("correct")
    score += 1
else:
    print("incorrect. The right answer is A picture that helps you see data clearly.")
    

answer = input("Can kids learn data science? Yes or No ")
if answer.lower() == "yes":
    print("correct")
    score += 1
else:
    print("incorrect. The right answer is yes.")

answer = input("Why is data science important?")
if answer.lower() == "assist to make smarter decisions":
    print("correct")
    score += 1
else:
    print("incorrect. The right answer is assist to make smarter decisions")
    
print("You got " + str(score) +" of five questions correct: " + str(round((score / 6)*100)) +"%")



