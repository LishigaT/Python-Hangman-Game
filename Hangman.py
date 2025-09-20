# Hangman Game
import random
from collections import Counter

foods = '''burger pizza sandwich fries taco donut nuggets burrito hotdog pasta popcorn muffin wrap samosa'''
foods = foods.split(' ')
word = random.choice(foods)

if __name__ == '__main__':
    print('Guess the word-> HINT: It is a popular fast food item!!')
    for i in word:
        print('_', end=' ')
    print()

    playing = True
    letterGuessed = ''
    chances = len(word) + 2
    flag = 0
    try:
        while (chances != 0) and flag == 0:  # Flag is updated when the word is correctly guessed
            print()
            chances -= 1

            try:
                guess = str(input('Enter a letter to guess: '))
            except:
                print('Enter only a letter!')
                continue
            if not guess.isalpha():
                print('Enter only a LETTER')
                continue
            elif len(guess) > 1:
                print('Enter only a SINGLE letter')
                continue
            elif guess in letterGuessed:
                print('You have already guessed that letter')
                continue
            if guess in word:
                k = word.count(guess)
                for _ in range(k):
                    letterGuessed += guess
            for char in word:
                if char in letterGuessed and (Counter(letterGuessed) != Counter(word)):
                    print(char, end=' ')
                elif (Counter(letterGuessed) == Counter(word)):
                    print("\nThe word is: ", end=' ')
                    print(word)
                    flag = 1
                    print('Ohhhooo !! Congratulations, You guessed the fast food item!')
                    break
                else:
                    print('_', end=' ')

        if chances <= 0 and (Counter(letterGuessed) != Counter(word)):
            print()
            print('You lost! Too much junk food guessing!')
            print('The word was "{}" '.format(word))

    except KeyboardInterrupt:
        print()
        print('Bye! Don’t forget to grab a snack ')
        exit()
