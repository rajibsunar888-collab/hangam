import random

# Hangman ASCII art dictionary
hangman_art = {
    0: ("   ",
        "   ",
        "   "),
    1: (" o ",
        "   ",
        "   "),
    2: (" o ",
        " | ",
        "   "),
    3: (" o ",
        "/| ",
        "   "),
    4: (" o ",
        "/|\\",
        "   "),
    5: (" o ",
        "/|\\",
        "/  "),
    6: (" o ",
        "/|\\",
        "/ \\")
}

# List of words to guess
words = ("parrot","car","leopard","bus",
        "tap","ant","tear","entertainment","valid","information","cartoon","tight","mental","math","physic","truck","gear","chough"
        "bison","boar","buffalo","chicken","grasshopper","goldfish","gull","human","swallow","wolf","wombat","wasp","termitr","tiger","pony","pengium",
        "salmon","turtle","vulture","swallow","skunk","salamander","pony","okapi","reindeer","information","computer","snake")

def display_man(wrong_attempt):
    print("\n" + "*" * 10) #separator line before the hint
    for line in hangman_art[wrong_attempt]:
        print(line)
    print("*" * 10 + "\n")#separator line after the hint

def display_hint(current_hint):
    print(" ".join(current_hint))# join letter or underscores with space

def display_answer(answer):
    print("The word was:", answer)

def main():
    #select the random word from list
    selected_word = random.choice(words)
    current_hint = ["_"] * len(selected_word)# this  show  how many letter player need to guess
    wrong_attempt = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_attempt)
        display_hint(current_hint)
     # ask the player to guess the letter
        guess = input("Enter a letter that you want:").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():#if player entered exactly one character and that is a letter
            print("Invalid input. Please enter a single alphabetical character.")
            continue

        if guess in guessed_letters:
            print(f"{guess} is already guessed.")   # inform the player,wheather they were ready or not to guess the  letter
            continue

        guessed_letters.add(guess)

        if guess in selected_word:
            # Update hint with correct guesses
            for i in range(len(selected_word)):
                if selected_word[i] == guess:   #check if the  letter match or not
                 current_hint[i] = guess   # if it matches,we can reveal this letter
        else:
            wrong_guesses += 1

        # Check win condition
        if "_" not in  current_hint:
            display_man(wrong_guesses)
            display_answer(selected_word)
            print("You Win!")
            is_running = False

        # Check lose condition
        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            display_answer(selected_word)
            print("you lose !,try again to win the match")
            is_running = False
#run the  code only while  the file is executed
if __name__ == "__main__":
    main()# start the hangnman game
