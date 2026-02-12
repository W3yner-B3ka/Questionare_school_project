#version 2.0

#This is my first python project
#this is mini quiz asking users what they like!

#Variables and constants
ADULT_AGE = 18 #This is my constant for age


#Welcome text
print("Welcome to this quiz, please enter your age just to make sure not too old")
age = int(input("Hey how old are you? Please enter your age"))

if age >= ADULT_AGE:
    #If age is over than 18, make them leave the game
    print("Why are you here? You wayyy to old to do this quiz")
    exit()
else:
    #Let the user continue if the user is less than 18
    print("Welcome to this quiz! Make sure you answer the questions truthfully")
    #user asks if you're ready to start the game
    ready = input("Are you ready to start the game?").lower() #make sure that all characters are lowercase
    #if yes, proceed the game
    if ready == "yes":
        print("Perfect, please answer my questions")
        #if no, let them leave
    else:
        print("Nevermind, please leave")
        exit()
    question = input("What do you like more, dog or cat?").lower()
    #if the answer is dog, proceed with more questions
    if question == "dog":
        print("Awww, Dogs are soooo cuteeeee")
        #ask a question of whos a better artist
        question_2_dog = input("Who is a better artist, Drake or kendrick lamar?").lower()
        #if its kendrick, hes the goat, if its not, then ask are you sure about that
        if question_2_dog == "kendrick lamar":
            print("He's the goat")
        elif question_2_dog == "drake":
            question = input("Are you sure about that?").lower()

# unfinished code, need to ask questions for people who chose cats
    elif question == "cat":
        #print that cats are cute
        print("I don't really like cats but theyyy are cuteeeeeee")
        #ask what do you need to do for breakfast?
        question_2_cat = input("What do you eat for breakfast?")
        #Print message and then add the input the user put
        print("Ohhh nice, I didn't know you didn't like, " + question)

    

    


    

