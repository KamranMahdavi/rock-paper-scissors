import random as rand

def RPS():
    print('Hello and welcome to the "Rock, Paper, Scissors" game.')
    print('The following is a briefing of the game rules that you might want to know beforehand:')
    print('Rock vs Paper: Paper wins.')
    print('Paper vs Scissor: Scissor wins.')
    print('Scissor vs Rock: Rock wins.')
    print("And if both you and the computer rolled the same, it'll end in a tie and you will have to draw again.")

    choiceValue = {1: 'r', 2: 'p', 3: 's'}
    while True:
        playerChoice = input('Enter "R" if you want to play Rock, "P" for Paper and "S" for Scissors (case insensitive).').lower()
        if playerChoice not in ['r', 'p', 's']:
            raise ValueError('Choice is not defined.')
        computerChoiceNum = rand.randint(1, 3)
        computerChoice = choiceValue[computerChoiceNum]
        ruleBook = {('r', 'p'): 'p', ('p', 's'): 's', ('s', 'r'): 'r', ('p', 'r'): 'p', ('s', 'p'): 's', ('r', 's'): 'r',
                    ('r', 'r'): 'Tie', ('p', 'p'): 'Tie', ('s', 's'): 'Tie'}
        result = ruleBook[(playerChoice, computerChoice)]
        print(f"Your choice: {playerChoice}")
        print(f"Computer's choice: {computerChoice}")
        if computerChoice == result:
            print('Computer Wins!')
        elif playerChoice == result:
            print('You Win!')
        else:
            print("It's a tie.")
        iterate = input("Do you want to play another round? Type Y for yes and N for no (case insensitive).").lower()
        if iterate not in ['y', 'n']:
            raise ValueError('Choice is not defined.')
        if iterate == 'y':
            print('Starting another round...')
            continue
        elif iterate == 'n':
            print('Thank you for playing.')
            break

if __name__ == "__main__":
    RPS()