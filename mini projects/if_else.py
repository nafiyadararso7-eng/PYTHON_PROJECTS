# this is more likely used for backend coding if else conditon todays lesson.
age=int(input("type your age?; "))
if age>=100 or  age<18:
    print("sorry you dont have the required age to sign up!!")
else:
    print("congrates you are allowed to sign up !!!")
#asking the user for response
user=input("would you like some food? yes/no: ")
if user== "yes":
    food=input("ok so what would you like sure?: ")
    print(f"so you what {food}")
else:
    print("so you need water?")
#asking the user for there names
name=input("enter you name sure?: ")
if name=="":
    print("nigga you didnt enter you name!!")
else:
    print(f"nice to meet you {name.capitalize}!!")
#so this is the test for if_else conditions for today
print("hello there i am now going to ask you some questions!!")
que=input("are you ready?: ")
# why i add the ".lower()" is that if the user type in capital letter 
# it will make it to lower and for interpritation purpose. 
if que.lower()=="yes":
    print(f"so if you say {que} lets dive to the question shall we.")
    age=int(input("how old are you?: "))
    if age>=18:
        print("you have been allowed to join this community ✨✅.")
    else:
        print("you are below the required age sorry 🙏😔!!!")
else:
    print(f"so you say '{que}' ok!! i will ask you next time!!")