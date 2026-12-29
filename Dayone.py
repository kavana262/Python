'''
Topics covered

1. Variables, data types (int, float, str, bool), type casting
2. Operators: arithmetic, comparison, logical
3. Input/output, f-strings
4. Conditionals: if/elif/else
'''

"""Where is Python used?
- Web development - Django, Flask, FastAPI.
- Artificial Intelligence and Machine Learning.
- Data Science.
- Automation.
- Backend development.
- Cybersecurity.


1.Variables= are named references used to store and access a value in a program 
eg:age=21
python doesn't require you to declare the variable type beforehand
can start with a letter and underscore and cannot contain space and cannot use spcl char and it is case sensitivity
python keywords cannot be used as variable name like if,else,while,for etc"""

age=20
name="kavana"
height=165
weight=77.9
rank,skills,goal=0,"Need to learn",15
a=b=c=100
print(age)
print(type(name))
print(height)
print(weight)
print(rank)
print(skills)
print(goal)
print(a)
print(b)
print(c) 

#HW1
student_name="kavana"
age=20
college="SUIET"
percentage=99.3
print(student_name)
print(age)
print(college)
print(percentage)

#HW2=swapping 
a=10
b=20
print(a)
print(b)
a,b=b,a
print(a)
print(b)


"""2.DATA TYPES=what kind of variable refers to
a).integer
b).float
c).string
d).Boolean"""
age=10
name="karthik"
print(type(name))
print(type(age))


"""3.TYPECASTING= converting a value from one data type to another 
For example, imagine a user enters their age as "20".

Python sees it as text, not a number.

If you want to perform mathematical calculations, you need to convert it.

Python has these conversion functions:
Function	Converts into
int()->	Integer
float()->	Float
str()->	String
bool()->	Boolean

a).Implicit type conversion=python automatiacally converts certain compatible types during operation
b).Explicitly type conversion=programmers manually converts th value """
#eg
name="20"
print(name)
print(type(name))
name=int(name)
print(name)
print(type(name))
#eg2
a=20
b=33.3
c=a+b
print(c)

#eg3
num="kavana"
num=str(num)
print(type(num))

#eg4
eg=12.93
eg=int(eg)
print(eg) #int removes the decimal point and it doesn't round

"""4.Operators=operator is a symbol or keyword that performs operations on values or  values
Types of operators:
1. Arithmetic operators -> +, -, *, /, //, %, **
2. Comparison operators -> ==, !=, >, <, >=, <=
3. Logical operators -> and, or, not
4. Assignment operators ->  =, +=, -=, *=, /=, //=, %=, **=, &=, \|=, ^=, >>=, <<=, @=
5. Membership operators ->  in, not in
6. Identity operators ->  is, is not """

#eg for arithmetic
a=10
b=20
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)  #Returns the remainder after division.
print(a//b) #Divides two values and rounds the result down(rounded one).
print(a**b)  #Raises a number to the power of another number.


#5.I/P ,O/p and f-string
#o/p=used to display to the user
#egs
nn="kavana"
age=200
print("what is u r name")
print("20")
print(nn,age)
print("kavana","CSE Undergraduate","SUIET",sep="-") #sep used to specify what shouls appear between multiple values
print("python",end=" ") #by default print() moves to a new lines after printing

 #i/p =taking or receiving data from a user while a program is running

#eg
age=input("Enter your age: ")
print(age)

#eg2
agge=int(input("Enter your age :"))
print(agge)
print(type(agge))

#F-string=An f-string allows us to insert variables and expressions directly inside a string.
#eg1
me="kavana"
umar=33
school="JSS"
print(f"My name is {me} and my age is {umar} and i am studying in {school}.")

#eg2
price = 199.98765
print(f"the price is {price:.3f}") #Formatting

"""6.CONDITIONAL:Conditional statements help Python make decisions.
 a).if
 b).if-else
 c).if-elif-else
 d).nested if

if=if excutes only when statement is true 
Syntax: 
if condition:
    statment """

#eg1:
n=10
if n>=10:
    print("True")


#if-else=if is for true and else is for false 
"""syntax:
if condition:
    statement
else:
    statement """

#eg
age=int(input("Enter your age:"))
if age>=18:
    print("Your eligible to vote")
else:
    print("Your not eligible to vote")


#if-elif-else=when we have more than two condition
"""syntax:
if condition:
    statement
elif condition:
    statement
elif condition:
    statement
    .
    .
    .
else:
    statement"""
#eg
a=int(input("Enter a number"))
if a<=100:
    print(f"{a} is less than 100")
elif a<=1000:
    print(f"{a} is more than 100 and less than or equal to 1000")
elif a<=10000:
    print(f"{a} is more than 1000 and less than or equal to 10000")
else:
    print(f"{a} is greater than 10000")


#nested if =if statment inside a if 
#eg
name="kavana"
password=123098
if name=="kavana":
    if password==123098:
        print("Login successfull")
    else:
        print("Wrong password")
else:
    print("wrong username")

#using logical operator in condition
#eg1
sal=int(input("Enter your salary:"))
cc=int(input("Enter your credit score:"))
if sal>=30000 and cc>=450:
    print("You can apply for loan")
else:
    print("You cannot apply for loan")

#eg2
day=input("Enter a day:").lower()
if day=="sunday" or day=="saturday":
    print("This is weekend ! enjoy bro ")
else:
    print("This is weekday so work your ass off")

#eg3
is_raining=True
if not is_raining: #not reverses the boolean value like if it is true it will become the false and viceverse
    print("Do not use umbrella ")


#Ternary =Shorter way to write if-else
#syntax=value_if_true if condition else value_if_false
number=int(input("Enter a number:"))
result="Even" if number%2==0 else "Odd"
print(result)