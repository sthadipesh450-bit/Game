import random
lists = ["scissors", "paper", "rock"]

while True:
    player = input("Please Enter Your Choice: (Scissors, Paper, Rock): ").lower()
    computer = random.choice(lists)

    print("Computer chose", computer)

    if player == computer:
        print("It is tie")

    elif(
        (player == "rock" and computer == "scissors" ) or 
        (player == "paper" and computer == "rock" ) or
        (player == "scissors" and computer == "paper" ) 
        ):
        print("Player won")
        break

    elif(
        (player == "scissors" and computer == "rock" ) or 
        (player == "rock" and computer == "paper" ) or
        (player == "paper" and computer == "scissors" )
    ):
        print("Computer won")
    else:
        print("Invalid coice")
