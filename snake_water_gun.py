import random
exit=0
print("Welcome to the Snake Water Gun Game ")
while(exit==0):
    user_input = int(input("""Choose the option given below : 
        1. Snake
        2. Water
        3. Gun
User Selects : """))

    comp_input = random.randint(1, 3)
    print(f"Computer selects : {comp_input}")
    if comp_input == user_input:
        print("TIE")
    else:
        if comp_input == 1:
            if user_input ==2:
                print("COMPUTER WINS 👏👏🥳🥳")
                exit=1
            if user_input == 3 :
                print("USER WINS 👏👏🥳🥳")
                exit=1
        elif comp_input == 2:
            if user_input ==3:
                print("COMPUTER WINS 👏👏🥳🥳")
                exit=1
            if user_input == 1 :
                print("USER WINS 👏👏🥳🥳")
                exit=1
        elif comp_input == 3:
            if user_input ==1:
                print("COMPUTER WINS 👏👏🥳🥳")
                exit=1
            if user_input == 2 :
                print("USER WINS 👏👏🥳🥳")
                exit=1