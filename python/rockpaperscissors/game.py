#The algorithim of a simple rock paper and scissors game.
#display the rules of the games
#accept the user choice
#validate the user input and ensure that it is within the options
#time for the computer to choose randomly
#compare both and choose winner
#display winner
#ask user if they want to play again
#repeat the game until user chooses exit

print("Welcome to the Rock-Paper-Scissors game \n")
print("Here are the winning rules\n")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissors -> Rock wins")
print("Paper vs Scissors -> Scissors win")

choices = ["Rock", "Paper", "Scissors"]

while True:

    print("Choose and option")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")

    try:
        choice = int(input("Choose and option(1-3)"))
        #int is an inbuilt function that will convert user input from string to integer because in python the input always returns a string even if the user put an int
    except ValueError:
        print("Please input a valid number: \n")
        continue

    while choice < 1 or choice > 3:
        choice = int(input("Please input the right optionn(1-3)"))

    user_choice = choices[choice -1]

