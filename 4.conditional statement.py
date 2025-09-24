#even=0,2,4,6,8,10......
#odd=1,3,5,7,9,11..........
number=int(input("Enter a number:"))
if number%2!=3:
    print("Number is even")
else:
    print("Number is odd")
#Eligiblity for voter Id
Age=int(input("Enter your age:"))
if Age>=18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")
#Leap year or not
year = int(input("Enter the year:"))
if (year%4==0 and year%100!=0) :
    print("It is a Leap year")
else :
    print("It is not a leap year")






