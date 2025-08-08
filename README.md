This is a word guessing game similar to Wordle.
You have six chance to guess the correct word.
After each guess you will receive color-coded feedback:
  .Yellow: The letter exists in the correct word but is in the wrong position.
  .Green: The letter is in the correct position
  .Cyan : The letter is not in the word at all.
This feedback helps you guess the correct word more efficiently

GAME_LOGIC:

The game selects a hidden word (can be hardcoded or randomly chosen from a list).
The player types a 5-letter guess.
The program compares the guess to the correct word:
Each letter is checked for existence and position.
The result is shown using color feedback via colorama.
The game continues until the word is guessed or 6 attempts are used.

