# bug to solve
name = input("try to input you name?: ")
r1 = name.capitalize().isalpha()
if name is True:
    print(f"nice to meet you {r1}")
    age = int(input("how old are you?: "))
    r2 = age.isdigit()
    if age is True:
        print(f"so you are {r2}old")
    else:
        print("you have entered an invalid text")
else:
    print("you have entered a wrong invalid stuff!!!")
# this one is the bebugged and corrected part of this👆👆👆 code
name = input("Try to input your name: ")

# Check if name contains only letters
if name.isalpha():
    if len(name) <= 2:
        print("are you serious this is your name this aint f*cking no bodys name!!!")
        exit()  # this is used to exit if we dont have the requested result#
    else:
        print(f"Nice to meet you, {name.capitalize()}!")

    age_input = input(f"don't mind me asking how old are you {name.capitalize()}?: ")

    # Check if age contains only digits
    if age_input.isdigit():
        age = int(age_input)
        if age < 18 or age >= 100:
            print("you are not allowed to enter this website ")
        else:
            print("you are accepted to interthis website.")

    else:
        print("You have entered an invalid age.")
else:
    print("You have entered an invalid name!")
# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
name = input("type any thing?: ")
# as we know this one is for the capitalization of the first letter
result = name.capitalize()
# this one is for indication that how many letters you write
r1 = len(name)
# this one is for the whole capitalization
r2 = name.upper()
# this one is to make all the letters lower
r3 = name.lower()
# this one is a lettle bit diferent because this are used to determine if it is alphabet or number
# by responding true/false
r4 = name.isdigit()
r5 = name.isalpha()
print(r5)
# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# the first question is about the name must not be more than 12 characters
name = input("name sir?: ")
r1 = name.capitalize()
# the "len" function is to indicate the length of characters
if len(r1) > 12:
    print("you name is more than 12 characters")
# the second question  is about the name must not contain
elif not r1.find(" ") == -1:
    print("your user name have spaces")
elif not r1.isalpha():
    print("you user name have not been allowed!!!")
else:
    print(f"nice to meet you {r1}!!!")
