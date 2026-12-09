
# Pokemon Quiz
# Created by Joseph Hinson on 12/9/26.
#import winsound

print ("########## Welcome to The Pokemon Quiz ##########")

pQuestions = ("What is the name of the first Pokemon in the Pokedex?",
              "What color is Pikachu?",
              "What type is Charizard?",
              "What is the name of the water type starter Pokemon in Gen 1?",
              "What is the name of the legendary bird Pokemon that is Electric type?")

pOptions = (("A. Bulbasaur", "B. Charmander", "C. Squirtle", "D. Pikachu"),
            ("A. Red", "B. Blue", "C. Yellow", "D. Green"),
            ("A. Fire/Flying", "B. Water", "C. Grass", "D. Dragon"),
            ("A. Squirtle", "B. Bulbasaur", "C. Charmander", "D. Psyduck"),
            ("A. Dugtrio", "B. Zapdos", "C. Moltres", "D. Rattata"))

pAnswers = ("A", "C", "A", "A", "B")
pGuesses = []
pScore = 0
pQuestion_num = 0

for question in pQuestions:
    print ("----------------------------")
    print (question)
    for option in pOptions[pQuestion_num]:
        print (option)
    guess = input("Enter (A, B, C, or D): ").upper()
    pGuesses.append(guess)

    if guess == pAnswers[pQuestion_num]:
        print ("CORRECT!")
        #winsound.PlaySound("272321d9.wav", winsound.SND_FILENAME)
        pScore += 1
    else:
        print ("WRONG!")
        print ("The correct answer is: " + pAnswers[pQuestion_num])
        #winsound.PlaySound("31223320.wav", winsound.SND_FILENAME)
    pQuestion_num += 1

print ("----------------------------")
print ("Quiz completed!")
print ("Your score is: " + str(pScore) + "/" + str(len(pQuestions)))