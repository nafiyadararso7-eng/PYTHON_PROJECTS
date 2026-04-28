#logical operation like or, and,not this are the things we are going to apply
#                      or = at least one condition must be true
#                      and = both condition must be true
#                      not = inverts the condition (not false, not true)
# we will ask the user for input
# >>>>now let start by "or" statment!!
#>>>>When we are dealing with or one of the variables should be true 
temp=int(input("enter the temprature level for today?: "))
is_raining=False
#if temp>35 or temp<0 or is_raining:
    #print("the schedule is cancelled!!")
#else:
 #   print("you have scheduele for tomorrow meeting!!")
#>>> let go to and shall we
#so for and to work the variables we are giving should be both true
if temp>35 and is_raining:
    print("the scheduel is on!!")
else:
    print("there is no schedule for today!!")
#>>>now lets try to use "not" other logical operator
temp = int(input("Try to type the temperature level now?: "))
sunny = False 
if temp<=30 and not sunny:
    print("it is cold out side so we must go!!")
else:
    print("the temprature is hot 🌡️🔥 so we are not going out side!!")