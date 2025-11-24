import random

class FruitQuiz:
    def __init__(self):
       self.fruits = {'apple':"red", 'orange':"orange", 'watermelon':"green", 'banana':"yellow"}
       
    def quiz(self):
        while(True):
            fruit, color = random.choice(list(self.fruits.items()))
            print("What is the colour of {}".format(fruit))
            userAnswer = input()
            if (userAnswer.lower() == color):
                print("You are correct!! :)")
            else:
                print("You are wrong!! How did you fail that simple question? :(")
                
            option = int(input("Enter 0, if you want to play again, otherwise enter 1: "))
            
            if (option):
                return "k"
                break
            
        
print("This is the fruit quiz")
fq = FruitQuiz()
fq.quiz()