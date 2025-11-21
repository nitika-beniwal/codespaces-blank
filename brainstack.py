import time
import sys
#Utility printing function 
def slow_print(text,delay=0.02):
    for ch in text:
        print(ch,end="")
        sys.stdout.flush()
        time.sleep(delay)
    print() 
#Player Stats
player={"Name":"Nix","XP":0,"Level":1,"Logic":10,"Algorithm":5,"Coding":0,"Debug":2}
#Level Up Function
def level_up():
    if player["XP"]>=player["Level"]*50:
        player["Level"]+=1
        player["Logic"]+=5
        player["Algorithm"]+=5
        player["Coding"]+=5
        slow_print(f"\n 🥳 LEVEL UP! You are now Level{player['Level']}!\n")
#Greeting the player
slow_print("✨ WELCOME TO THE REALM OF LOGICIA!✨")
slow_print("You're Nix, the Problem Solver.\n")

#CHAPTER 1
slow_print("📍 CHAPTER 1: The Village of Inputa")
slow_print("Quest1: The Lost Series 🔢")
slow_print("To earn XP, answer this:")
ans=input("Write an algorithm to find sum of first n natural numbers:").strip()
slow_print("\n GREAT! You reconstructed a step of the series.")
player["XP"]+=20
level_up()
# FLOWCHART QUEST
slow_print("\n Quest2:River of Decisions🏞️")
slow_print("identify whether this flowchart decision is EVEN or ODD?")
num=int(input("\n Enter a number to test="))
if num%2==0:
    slow_print("The river glows Blue. It's EVEN! 🌊")
else:
    slow_print("The river turns RED. It's ODD!🔥")    
player["XP"]+=20
level_up()

#MINI BOSS
slow_print("\n 🦊 Mini Boss:The Confusion Beast")
slow_print("Arrange the steps of this algorithm:")
steps=["1.Store original value",
       "2.If reversed number equals original-->Palindrome",
       "3.Input number n",
        "4.Else--> Not Palindrome",
         "5.Reverse the number using loop"]
slow_print("\n Here are the jumbled steps:")
for s in steps:
    slow_print(s)
order=input("\n Enter correct order using numbers(e.g. 1,2,3,4):")
if order.replace("","")=="31524":
   slow_print("\n YOU DEFEATED THE CONFUSION BEAST!🦊⚡️")   
   player["XP"]+=10
level_up()

#CHAPTER 2
slow_print("\n 📍CHAPTER 2: Forest of Variables🌲")
slow_print("Quest: VALID or INVALID variable name?")
varname=input("\n Is this variable valid in python?'_sum'(yes/no):").lower()
if varname=="yes":
    slow_print("CORRECT! The trees whisper your name.🌳")
    player["XP"]+=20
else:
    slow_print("Incorrect. The Trees Sigh.😮‍💨 ") 
    player["XP"]+=5
level_up()

#OPERATOR BOSS
slow_print("\n 🐍 Boss Battle: The Operator Serpent")
expr=(5+3*2>10)and(4!=5)
ans=input("\n What is the result of: 5+3*2>10 and 4!=5?(true/false):").lower()
if (ans=="true" and expr) or (ans=="false" and not expr):
    slow_print("\n YOU SLAYED THE SERPENT WITH LOGIC🐍⚡️")
    player["XP"]+=40    
else:
    slow_print("\n THR SERPENT BIT YOU! You escape barely.🐍")    
    player["XP"]+=10
level_up()

#SHOWING FINAL STATS
slow_print("\n 🎖️FINAL STATS🎖️")
for key,value in player.items():
    slow_print(f"{key}:{value}")
slow_print("\n 🌟END OF DEMO🌟")    