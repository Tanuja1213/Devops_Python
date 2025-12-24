# function=kaam

def sum_of_num():
    num1 = int(input("enter num1:- "))
    num2 = int(input("enter num2 :- "))
    sum = num1 + num2
    print (sum)

env = input("enter env:- ")

if env == "prod":
    sum_of_num()


