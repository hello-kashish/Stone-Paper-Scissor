import random
   
def game(c,u_input):
        print("*"*50)
        print("RESULT IS ")
        print("*"*50)
        
        
        if c == u_input:
            print("its a tie")
        elif (u_input == "rock" and c== "paper" or u_input=="paper" and c== "scissor" or u_input=="scissor" and c== "paper" ):
            print(f"your choice = {u_input} and computer choice = {c}  and you loose the match")
        else:    
            print(f"your choice  = {u_input} and computer choice is  = {c}  and you won the match")
            
                   
def program():
    choices=["rock","paper","scissor"]
    
    while True:
        c=random.choice(choices)
        
        print("="*40)
        print("LET'S PLAY ROCK PAPER & SCISSOR ")
        print("="*40)
        
        u_input=input("enter your choice =  " ).strip().lower()
        
        if u_input in choices:
            game(c,u_input)
            
        elif u_input=="end":
            break
        else:
            print("invalid input")
        
        
program()
