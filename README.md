# Rock, Paper, Scissors

A Python command-line program that allows the user to play the Rock, Paper, Scissors game against the computer, with input validation and replay functionality.

## Features

- Play Rock, Paper, Scissors against the computer
- Randomized computer choice
- Input validation (case insensitive)
- Option to replay after each round
- Two different implementations included

## Versions

- `rock_paper_scissors_v1.py`: Initial implementation using a rule-based approach (use of a "rulebook")
- `rock_paper_scissors_v2.py`: Improved version with a logic-based approach

## Notes

- Designed to run in a standard Python terminal environment.
- Input is case-insensitive
- Some IDEs like VSCode may buffer output differently.

## Usage

Run either of the versions in the terminal:

```
python rock-paper-scissors-v2.py
```

then follow the on-screen instructions.

### Example

```
Hello and welcome to the "Rock, Paper, Scissors" game.
The following is a briefing of the game rules that you might want to know beforehand:
Rock vs Paper: Paper wins.
Paper vs Scissor: Scissor wins.
Scissor vs Rock: Rock wins.
And if both you and the computer rolled the same, it'll end in a tie and you will have to draw again.
Enter "R" if you want to play Rock, "P" for Paper and "S" for Scissors (case insensitive).r
Your choice: r
Computer's choice: s
You Win!
Do you want to play another round? Type Y for yes and N for no (case insensitive).n
Thank you for playing.
```

