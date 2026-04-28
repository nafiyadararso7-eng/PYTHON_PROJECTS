#greeting part
print("hello there😊!")
print("so,let start by introducing our self shall we.")
name=str(input("what is your name? "))
print(f"nice to meet you {name} so ")
age=int(input(f"so how old are you {name}? "))
print(f"so, {name} you are {age} years old, wow that is amazing")
ask= input(f"so what are you up to {name}? ")
print(f"so you want to do some {ask} ok lets start doing it.")
# no graphics but it is mini calculator
if ask=="maths":
    print(f"so you want to do some {ask} ok lets start doing it.")
    print("shall we? ")
    print("good!!!")
    print("so let start doing some basic calculations.")
    ope=input("by what type of operation do you want to work '+,-,/,* ; ")
    num1=float(input("try to input any number as you can please?: "))
    num2=float(input("try to input any number as you can please?: "))
    #addition
    if ope=="+":
        result=num1+num2
        print(result)
    #multiplication
    elif ope=="*":
        result=num1*num2
        print(result)
    #division
    elif ope=="/":
        result=num1/num2
        print(result)
    #subtraction
    elif ope=="-":
        result=num1-num2
        print(result)
else:
    # reminder(module)
    print("let jump to another topic which is not calculation by calculator.")
    x=int(input("try to input any value for x?: "))
    y=int(input("try to input any value for y?: "))
    z=x%y
    print(f"{z} and this is called the module!!")
    #now let start by convertion some units
    a=float(input("try to put any decimal number you want?: "))
    b=int(input("try to put any negative number?: "))
    c=int(input("try to put any whole number?: "))
    # now you job is to create calculation using operations and convertion series
    print("now we will try to find this questions.")
    print("r=round(a)+abs(b)")
    r=round(a)+abs(b)
    print(r)
    print("r2=pow(c,2)*abs(b)")
    r2=pow(c,2)*abs(b)
    print(r2)
    print("r3=min(a,b,c)+pow(b,3)")
    r3=min(a,b,c)+pow(b,3)
    print(r3)
    print("this is all we have for today.") 
    print("thank you is my second practice project!!!")