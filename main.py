import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
word_list = [
    "apple", "banana", "grape", "orange", "melon", "berry", "mango", "peach",
    "cherry", "kiwi", "pear", "plum", "lemon", "lime", "olive", "papaya",
    "guava", "fig", "date", "coconut", "apricot", "durian", "lychee", "quince",
    "tomato", "onion", "garlic", "ginger", "celery", "spinach", "carrot",
    "radish", "turnip", "beet", "potato", "pepper", "chili", "parsley",
    "thyme", "basil", "mint", "sage", "tulip"
]

chosen_word = random.choice(word_list)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

#TODO-1: - Use a while loop to let the user guess again.
display = ""
word = []
for number in range(0,len(chosen_word)):
    word.append('_')
lives = 6
guessed = ''
print(f'You have {lives} lives')

while display != chosen_word and lives > 0:
    guess = input("Guess a letter: ").lower()
    guessed += guess
    counter = 0
    if lives == 6:
        print(stages[lives])
#TODO-2: Change the for loop so that you keep the previous correct letters in display.
    for letter in chosen_word:
        if letter == guess:
            word[counter] = guess
            counter += 1
        elif guess in chosen_word:
            counter += 1
    if guess not in chosen_word:
        lives -= 1
        print(stages[lives])
    print(f'You have {lives} lives left')

    display = "".join(word)
    print(display)
    print(f'You have already chosen this letters: {guessed}')
if lives > 0:
    print('You Win! the word was: ', display)
else:
    print('You are Dead')


