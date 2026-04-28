#writing weight converter code
weight=float(input("try to input your weight?: "))
unit=input("kg or lb?: ")
# so now after geting the user input we will try to convert
if unit=="kg":
    result=weight*0.45359237
    print(f"{result}kg")
elif unit=="lb":
    result=weight*2.20462262
    print(f"{result}lb")
else:
    print(f"{unit} is not valid!!")
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# now  we will try to create a temprature conversition program
# try to ask the user for the temprature by input
temp=float(input("try to input any temprature?: "))
opra=input("choose between cel,far?: ")
#try to constract if and else conditions for the calculation purpose
if opra=="far":
    result=temp*9/5+32
    print(f"{result}°F")
elif opra=="cel":
    result=temp-32*5/9
    print(f"{result}°C")
else:
    print(f"{opra} is not valid convertion.")
print("so this is the answer as you see in the above!!")