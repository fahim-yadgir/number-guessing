import random

n = random.randint(1,11)

guesess = 0

a = 1

while(a!=n):
    a = int(input("enter a number : "))
    if(a>n):
        print("lower number please : ")
    elif(a<n):
        print("higher number please : ")
    guesess += 1

print(f"you have to guesse the number in {guesess} attemps")