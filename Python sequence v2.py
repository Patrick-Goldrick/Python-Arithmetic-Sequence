#*********************************Mathematical concepts in programming*******************************************************************************************************

def arithmetic_sequence(a1, d, n): #Here we define our functions to help reuse code, so that the program is more organised and tidy.
    return a1 + (n - 1) *d


username = input ("Hello and welcome to the sequence program. This program was designed to analyse traffic flow at specific times. Please enter your username to begin the program:")
print(f"Welcome - {username}") #input command for user input which stores the users name for later.

while True: #We will implement a while loop in order to allow the user to select which checkpoint they wish to view. It also allows us to add functionality to our program.
    choice = input (f"{username}, to view the documented checkpoints, please choose from the following options (-'1'-'2'-'3'-)") #This allows the user to select from the 3 checkpoints.

    if choice == '1': #The if statement ensures that the correct checkpoint has been chosen.
        print ("Checkpoint 1 has been selected, generating sequence data....")
        index = 12 #This sets the index variable to the correct amount.
        term_difference = 4 #This sets the term difference to the correct amount so that the sequence correctly calculates the terms.
        sequence_length = 60 #This sets the amount of terms to the correct amount, which is set at 60, representing each minute in an hour.

        for minute in range (1, sequence_length + 1):
            cars = arithmetic_sequence(index, term_difference, minute)
            print (f"Sequence 1 has been generated. At minute: {minute} The amount of Cars = {cars}")

    elif choice == '2':
        print ("Checkpoint 2 has been selected, generating sequence data...")
        index = 8 #This sets the index variable to the correct amount.
        term_difference = 5 #This sets the term difference to the correct amount so that the sequence correctly calculates the terms.
        sequence_length = 60 #This sets the amount of terms to the correct amount, which is set at 60, representing each minute in an hour.

        for minute in range (1, sequence_length + 1):
            cars = arithmetic_sequence(index, term_difference, minute)
            print (f"Sequence 2 has been generated. At minute: {minute} The amount of Cars = {cars}")

    elif choice == '3':
        print ("Checkpoint 3 has been selected, generating sequence data...")
        index = 15 #This sets the index variable to the correct amount.
        term_difference = 2 #This sets the term difference to the correct amount so that the sequence correctly calculates the terms.
        sequence_length = 60 #This sets the amount of terms to the correct amount, which is set at 60, representing each minute in an hour.

        for minute in range (1, sequence_length + 1):
            cars = arithmetic_sequence(index, term_difference, minute)
            print (f"Sequence 3 has been generated. At minute: {minute} The amount of Cars = {cars}")

    else:
        print ("invalid checkpoint detected, please choose from the valid documented checkpoints.")
