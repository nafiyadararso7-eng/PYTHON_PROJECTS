                                                               #     so this are called conditional exprestions    #
#this is the simplest but more complex than it looks
age=int(input("how old are you?: "))

#now lets make the short form of this code
print("you are allowed!!" if 18 <= age <= 90 else "you are not allowed!!!")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#this is all about writing a code by using a short cut for if else conditions
score = int(input("Enter your score: "))
if score >= 90:
    print("Excellent")
elif score >= 75:
    print("Good")
elif score >= 50:
    print("Pass")
else:
    print("Fail")
# try to write the short form of this code
print("Excellent" if score >= 90 else "Good" if score >= 75 else "Pass" if score >= 50 else "Fail")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
num=int(input("try to input any positive or nagative number?: "))
if num>0:
    print("positive")
else:
    print("negative")
# now lets try to make it in a short form
print("positive"if num>0 else "negative")
result="even" if num%2==0 else "odd"
print(result)
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#other simple example
x=int(input("try to input any number for x? "))
y=int(input("try to input any number possible for y? "))
#es that i can practice with them to write a code
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")
#&&&&&&&&&&&&&&&&&&&&& short form &&&&&&&&&&&&&&&&&&&&&&&&&&&&
print("even"if num %2==0 else "odd")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#other example
x = int(input("Enter a number: "))
if x > 0:
    print("Positive")
elif x == 0:
    print("Zero")
else:
    print("Negative") 
#&&&&&&&&&&&&&&&&&& short form &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
print("positive" if x>0 else "negative" "zero" if x==0 else "zero")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#other example
age = int(input("Enter your age: "))
if age >= 18:
    print("You can vote!")
else:
    print("You are too young to vote.")
#&&&&&&&&&&&&&&&&& short form &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
print("you can vote" if age>=18 else "you are to young to vote.")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#other example for practice
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("A is larger")
else:
    print("B is larger")
#&&&&&&&&&&&&&&&&&&&& short form &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
print("A is larger" if a>b else "is larger.")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# other examples questions
temp = int(input("Enter temperature: "))
if temp > 30:
    print("It’s hot!")
else:
    print("It’s cool!")
#&&&&&&&&&&&&&&&&&&&& short form &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
print("it's hot" if temp>30 else "its cold")