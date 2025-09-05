import random

wordList = [
    "apple", "ball", "cat", "dog", "book", "pen", "sun", "moon", "star", "fish",
    "pencil", "notebook", "eraser", "computer", "teacher", "student", "library", "classroom", "bottle", "chair",
    "tiger", "elephant", "giraffe", "lion", "zebra", "forest", "mountain", "river", "desert", "ocean",
    "python", "java", "coding", "variable", "function", "algorithm", "compiler", "debug", "programming", "software",
    "pizza", "chocolate", "football", "cricket", "guitar", "music", "friendship", "holiday", "travel", "adventure"
]


word = random.choice(wordList)

guessedWord = ['_'] * len(word)

attempts = 10

while attempts > 0:
   
    print("\nCurrent word: " + ' '.join(guessedWord))

    guess = input("Guess a letter: ").lower()
   
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        print("Great guess!")
    else:
        attempts -= 1
        print("Wrong guess! Attempts left: " + str(attempts))
    if '_' not in guessedWord:
        print("\nCongratulations!! You guessed the word: " + word)
        break
else:
    print("\nYou've run out of attempts! The word was: " + word)
