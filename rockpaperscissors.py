import random

exit = False
user_points = 0
computer_points = 0 
while  exit == False :
    options = ["rock","paper","scissors"]
    user_input = input("Choose :rock , paper , scissors or exit  :\n")
    computer_input = random.choice(options)


    if user_input == "exit":
        print("Game ended")
        print("your total score is  "+str(user_points)+"computer total score is  "+str(computer_points))
        exit = True
    if user_input == "rock":

        if computer_input == "rock":
            print("your input is rock")
            print("computer input is rock")
            print("It is a tie!")

        elif computer_input == "paper":
            print("Your input is rock ")
            print ("computer input is paper")
            print("computer  wins !!")
            computer_points += 1

        elif computer_input == "scissors":
            print("Your input is rock ")
            print ("computer input is scissors")
            print("You  win !!")
            user_points += 1

    elif user_input == "paper":

        if computer_input == "rock":
            print("Your input is paper ")
            print ("computer input is rock")
            print("You  win !!")
            user_points += 1

        elif computer_input == "paper":
            print("Your input is paper ")
            print ("computer input is paper")
            print("It is tie !!")
         
        elif computer_input == "scissors":
            print("Your input is paper ")
            print ("computer input is scissors")
            print("computer  wins !!")
            computer_points += 1

    elif user_input == "scissors":

        if computer_input == "rock":
            print("Your input is scissors ")
            print ("computer input is rock")
            print("computer  wins !!")
            computer_points += 1

        elif computer_input == "paper":
            print("Your input is scissors ")
            print ("computer input is paper")
            print("You  win !!")
            user_points += 1
         
        elif computer_input == "scissors":
            print("Your input is scissors ")
            print ("computer input is scissors")
            print("It is tie !")
   
    elif user_input != "rock" or user_input != "paper" or user_input != "scissors":
        print("Invalid input ")

    print("Your points:",user_points," ","Computer points: ",computer_points)
        