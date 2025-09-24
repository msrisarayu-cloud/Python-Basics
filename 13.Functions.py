def greet(name,branch):
    print("Hello World!",name,branch)
greet("sarayu","CSE AIML")
name = "sarayu"
print("Hello!",name)
def greet(name,rollno):
    print("Hello!",name,"your rollno is",rollno)
greet("sarayu","J7")
def greet(rollno,name):
    print("Hello!",name,"your rollno is",rollno)
greet(name = "sarayu",rollno = "J7")
def greet(name = "sarayu"):
    print("Hello!",name)
greet()
greet(name = "Aaradhya")
def sum1(*list):
    sum2 = 0
    for i in range(len(list)):
        sum2 = sum2+list[i]
    print(sum2)
sum1(10,20,30,40,50)
def details(**info):
    for i,j in info.items():
        print(i,":",j)
details(name = "sarayu",Rollno = "J7",Branch = "CSM-C")
x = 10
def var1():
    y = 5
    print("inside var1 function",x)
var1()
def var2():
    print("inside var2 function",x)
var2()
print("outside function",x)
# lambda function
def sqe(a):
    print(a*a)
sqe(5)