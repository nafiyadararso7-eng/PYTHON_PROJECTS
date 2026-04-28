# challenging chat gpt questions
#first question find the area and the circumference of a circle
import math
#level 1
#this part was for area and circumfrence
rad=int(input('try to input any whole number foe the rad?: '))
area=math.pi*pow(rad,2)
circ=2*math.pi*rad
print(f'this is the area {area}.')
print(f'this is the circumfrence of a circle {circ}.')
#and 2nd now this part is Find the length of the diagonal of a rectangle
l=int(input('try to input any lenght that you assume is perfect?; '))
w=int(input('try to input any width value?; '))
d=math.sqrt(pow(l,2)+pow(w,2))
print(f'so the anwer will be {d}')
# the 3rd question is Round up or down any number using:
x=float(input('try to input any decimal number?; '))
#>>>>celi is to round up a number e.g:- if 5.5=rounded up to "6"
u=math.ceil(x)
#>>>>floor is to round down a number e.g:- if 5.5=rounded down to "5"
d=math.floor(x)
print(u)
print(d)
#level 2
#Solve a quadratic equation
a=float(input("enter any number?: "))
b=float(input("enter any number?: "))
c=float(input("enter any number?: "))
x=(-b+math.sqrt(pow(b,2)-4*a*c))/(2*a)
x2=(-b-math.sqrt(pow(b,2)-4*a*c))/(2*a)
print(f"so the answer for this question is {x} and {x2}")