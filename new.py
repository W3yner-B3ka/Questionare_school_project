# version 4.0

# This is my first python project
# this is mini quiz asking users what they like!

# import module
import os  # this will import operating system
import time  # this will import time to delay the questions for a while

# Variables and constants
ADULT_AGE = 18  # This is my constant for age

# This will contain all of the questions(in order)
questions_list = [
    "1. What do you like more, dog or cat? ",
    "2. Who is a better artist, Drake or kendrick lamar? ",
    "3. What is your favourite food? ",
    "4. Do you behave well in school? ",
    "5. What do you usually buy from the tuck shop? ",
    "6. What is your favourite subject in school? ",
    "7. Who is your favourite teacher? ",
    "8. What sport do you play in school? ",
    "9. Do you prefer dominos or pizza hut? ",
    "10. Are you a performative person and drink matcha often? ",
]

# This list will contain all of the responses(in order)
responses_list = [
    "Okayyy, that is a very intrestingg choicee :) ",
    "Oh, I didn't know you were like that...",
    "... I've never met someone with that preference...",
    "Yessss that's a good user right here :)",
    "Whatttt, that is soooo expensiveeeeee!!",
    "Oops, looks like I'm not one of you at allll",
    "Me too, they're nice to me!!!",
    "At least you have something to do at school. I respect you :)",
    "Interesting, not really what I would expect....",
    "Uhhhhh, can we hang out sometime????",
]


# This function will clear the text after the user answers the quiz
def clear_text():
    # clear the console if the os name is windows, else clear if its another operating system
    os.system("cls" if os.name == "nt" else "clear")


# This function will loop through the questions order by order
# The parameters are questions and responses
def ask_questions(questions, responses):
    """The list of questions --represented as q--
    will loop through the questions in order
    within the range of how many
    questions are inside the list"""
    for q in range(len(questions)):
        # wait for the user input from the questions
        user_answer = input(questions[q])
        # print the responses previously defined from the responses_list in order after user input
        print(responses[q])
        # wait for 1.5s
        time.sleep(1.5)
        # then clear the text
        clear_text()


# This main function will run the main code
def main():
    # Welcome text
    print("Welcome to this quiz, please enter your age just to make sure not too old")
    age = int(input("Hey how old are you? Please enter your age"))

    if age >= ADULT_AGE:
        # If age is over than 18, make them leave the game
        print("Why are you here? You wayyy to old to do this quiz")
        exit()
    else:
        # Let the user continue if the user is less than 18
        print("Welcome to this quiz! Make sure you answer the questions truthfully")
        # user asks if you're ready to start the game
        ready = input(
            "Are you ready to start the game?"
        ).lower()  # make sure that all characters are lowercase
    # if yes, proceed the game
    if ready == "yes":
        print("Perfect, please answer my questions")
        time.sleep(1.5)  # This will add a delay
        clear_text()  # This runs the clear_text function
        # run the ask_questions function with the parameters of questions being questions_list
        # and responses_list we defined previously.
        ask_questions(questions_list, responses_list)
        # if no, let them leave
    else:
        print("Nevermind, please leave")
        exit()


main()
