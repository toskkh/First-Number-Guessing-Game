#Random Number Guessing Game1

import random #this imports the random thing, which is for random numbers

print("Welcome to the guessing game! Press Enter to... well, enter.") #this is a welcome message. not much to it.

menu = input("--| Main Menu |--\n1: Start Game\n2: Tutorial\n3: Credits\n4: Exit\nEnter an Option: ") #this is a main menu, with options for different well... options.
if menu == "1":
    print("Loading Game...") #this isnt actually a loading screen, but it is a loading message. not much to it.
    options = input("Choose a Difficulty:\n1: Easy\n2: Intermediate\n3: Hard\n4: Impossible\n5: Custom\n Enter an Option: ") #basically the user can select how hard they want the game to be.
    if options == "1":
        print("Easy Mode Selected:") #another unneeded loading message, but this one is for easy mode.
        numberez = random.randint(1, 10) #this defines the parameters for the random number generator. A separate variable is used to store the random number generated.
        guessez = int(input("Guess a number between 1 and 10: ")) #this allows the user to actually guess a number.
        if numberez == guessez: #this compares the numberez var to the guessez var. if both are the same, the user wins.
            print(" You WIN!!! You correctly guessed the number! The number was " + str(numberez) + ".") #this is a win message, which tells the user they won and what the number was.
        else:
            print(" cmon man. its easy mode. i dont know how you could have lost. The number was " + str(numberez) + ".") #this is a lose message, which tells the user they lost and what the number was.
    if options == "2":
        print("Intermediate Mode Selected:") #i do not need to explain what this is.
        numbermed = random.randint(1, 50) #i do not need to explain what THIS is either.
        guessmed = int(input("Guess a number between 1 and 50: "))
        if numbermed == guessmed:
            print(" You WIN!!! You correctly guessed the number! The number was " + str(numbermed) + ".")
        else:
            print(" you lost... its okay though, the last guy who played this lost on easy mode.\ndont beat yourself up about it. The number was " + str(numbermed) + ".")
    if options == "3":
        print("Hard Mode Selected:")
        numberhard = random.randint(1, 100)
        guesshard = int(input("Guess a number between 1 and 100: "))
        if numberhard == guesshard:
            print(" You WIN!!!! now, i have to admit. you are pretty good at this game. The number was " + str(numberhard) + ".")
        else:
            print(" you lost... kinda expected, but its whatever. The number was " + str(numberhard) + ".")
    if options == "4":
        print("Impossible Mode Selected:")
        numberimp = random.randint(1, 18446744073709551614) #if they win this one, they are a god. this is the max number for a 64 bit integer.
        guessimp = int(input("Guess a number between 1 and 18446744073709551614: "))
        if numberimp == guessimp:
            print(" idk wether or not to be excited or scared. you are a god. The number was " + str(numberimp) + ".")
        else:
            print(" you lost... i mean, its impossible mode. what did you expect? The number was " + str(numberimp) + ".")
    if options == "5":
        print("Custom Mode Selected:")
        custommin = int(input("Enter a minimum number: ")) #this allows the user to set a minimum number for the random number generator.
        custommax = int(input("Enter a maximum number: ")) #this allows the user to set a maximum number for the random number generator.
        numbercustom = random.randint(custommin, custommax) #this generates a random number between the min and max numbers set by the user.
        guesscustom = int(input("Guess a number between " + str(custommin) + " and " + str(custommax) + ": ")) #this allows the user to guess a number between the min and max numbers set by the user.
        if numbercustom == guesscustom:
            print(" You WIN!!! You correctly guessed the number! The number was " + str(numbercustom) + ".")
        else:
            print(" you lost... its okay though, you can always try again. The number was " + str(numbercustom) + ".")
if menu == "2":
    print("Tutorial Selected. Press Enter to Continue.") #this is a tutorial message, which tells the user that they selected the tutorial option.
    print("basically, the game is a guessing game. you have to guess a number between a certain range. if you guess the number correctly, you win. if you guess the number incorrectly, you lose. there are different difficulty levels, which change the range of numbers you can guess from. easy mode is between 1 and 10, intermediate mode is between 1 and 50, hard mode is between 1 and 100, impossible mode is between 1 and 18446744073709551614, and custom mode allows you to set your own range of numbers to guess from.")
if menu == "3":
    print("Credits Selected. Press Enter to Continue. ")
    print("idk if you typed 3 by accident or not, but here are the credits. this game was made by me, a random person on the internet. i made this game in python, and it took me a while to make it. i hope you enjoy playing it as much as i enjoyed making it.")
if menu == "4":
    print("Exit Selected. Press Enter to Exit. ")
    print("thanks for playing! i hope you enjoyed it. if you have any feedback, please let me know. have a great day!")


