#For loop=A for loop is used to repeat a block of code multiple times.
#syntax:
# for variable in sequence:
#   statements
#eg1=print number fro 1 to 10
n=10
for i in range(n):
    print(i)

#eg2=print hello 10 times
for i in range(10):
    print("Hello")

#eg3=range(start,stop(excludes))
for i in range(1,11):
    print(i)

#eg4= #range(start,stop(excludes),step)
for i in range(1,11,2):
    print(i)


"""
while=A while loop executes a block of code repeatedly as long as a given condition is True.
It is used when number of repetion is not known 
while condition:
    statement
    update  """

#eg1
i=3
while i<=10:
    print(i)
    i+=1  #if we dont update this we created an infinity loop

#eg2=print number from 1 to 10
i=1
while i<=10:
    print(i)
    i+=1

#eg3=print even numbers from 2 to 20
i=2
while i<=20:
   print(i)
   i+=2

#eg4=print the multiplication table of 5
i=5
while i<=50:
    print(i)
    i+=5

#Break=The break statement is used to stop a loop immediately, even if the loop condition is still True.
#break means exit the loop

#eg1
for i in range(4,10):
    if i==7:
        break
    print(i)


#eg21. Print numbers from 1 to 10, but stop when the number reaches 6.
for i in range(1,10):
    if i==6:
        break
    print(i)

#eg2. Print numbers from 1 to 20, but stop when the number reaches 10.

for i in range(1,20):
    if i==10:
        break
    print(i)


#Continue=The continue statement skips the current iteration and moves to the next iteration of the loop.

#eg1
for i in  range(1,20):
      if i==10:
          continue
      print(i)
      
#eg2. Print odd numbers from 1 to 20 using continue.
for i in range(1,20):
     if i%2==0:
          continue
     print(i)


#eg3. Print numbers from 1 to 10 but skip all numbers divisible by 3.
for j in range(1,10):
     if j%3==0:
          continue
     print(j)


#eg3. Print numbers from 1 to 10 but skip 5.
for k in range(1,11):
     if k==5:
          continue
     print(k) 
     


"""Function=Function is a reusable block of code that performs a particular task
Syntax:
def function_name():
    # code to execute """

#eg1
def pri():  #declaring the function
    print("Hello! I am kavana")

pri()  #Calling the function(we should call the function) 

#eg2
def dog():
    print("bark")
dog()
dog()
dog()
dog()

#Parameters =parameters are variables written inside the paranthesises when defining a function
#arguments=arguments are the actual valuess we pass  when calling a function

#eg1
def call(name):  #here in fun name is called parameter
    print(f"Hi! {name}")
call("kavana")  #here kavana is argument
call("dhanya")   #here dhanya is an argument


#Multiple parameters
#eg1
def info(name,roll_no,age):
    print(f"Hi! Your name is {name}.")
    print(f"Your Roll number is {roll_no}.\nYour age is {age}.")
info("kavana",67,20)
info("Lavanya",76,20)
info("Dhanya",45,20)


#eg2
def add(a,b,c):
    return a+b+c
print(add(2,3,4))
print(add(5,6,7))


#return=the return statement is used a value back from a function
def sub(a,b):
    return a-b
print(sub(23,20))


#Default Arguments=A default argument is a value already assigned to a parameter in a function definition.
def greet(name="Kavana"):
    print("Hello", name)

greet()
greet("Rahul")
#eg
def student(name="Kavana", age=20):
    print(name)
    print(age)

student()
student("Rahul", 21)
#Non-default parameters must come before default parameters.
#eg:correct
def student(name, age=20):
    print(name, age)

 #incorrect
def student(age=20, name):
    print(name, age)    