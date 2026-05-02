import random as rand

def RPS():
    print('Hello and welcome to the "Rock, Paper, Scissors" game.')
    print('The following is a briefing of the game rules that you might want to know beforehand:')
    print('Rock vs Paper: Paper wins.')
    print('Paper vs Scissor: Scissor wins.')
    print('Scissor vs Rock: Rock wins.')
    print("And if both you and the computer rolled the same, it'll end in a tie and you will have to draw again.")

    let_to_num = {'r': 1, 'p': 2, 's': 3}
    num_to_let = {1: 'r', 2: 'p', 3: 's'}

    while True:
        playerChoice = input('Enter "R" if you want to play Rock, "P" for Paper and "S" for Scissors (case insensitive).')
        if playerChoice.lower() not in ['r', 'p', 's']:
            print('Choice is not defined.')
            continue
        computerChoiceNum = rand.randint(1, 3)
        computerChoice = num_to_let[computerChoiceNum]
        playerChoiceNum = let_to_num[playerChoice.lower()]
        print(f"Your choice: {playerChoice}")
        print(f"Computer's choice: {computerChoice}")
        
        determinant = abs(computerChoiceNum - playerChoiceNum)

        if determinant > 1:
            result = min(computerChoiceNum, playerChoiceNum)
        else:
            result = max(computerChoiceNum, playerChoiceNum)

        if computerChoiceNum == playerChoiceNum:
            print("It's a tie.")
        elif playerChoiceNum == result:
            print('You Win!')
        else:
            print('Computer Wins!')

        while True:
            iterate = input("Do you want to play another round? Type Y for yes and N for no (case insensitive).")
            answer = iterate.lower()
            if answer not in ['y', 'n']:
                print('The only valid choices are Y and N (case insensitive). Try again.')
                continue
            if answer == 'y':
                print('Starting another round...')
                break
            elif answer == 'n':
                print('Thank you for playing.')
                return

if __name__ == "__main__":
    RPS()