#%%
#Basic Problems on Recursion
#1. Print a name 5 times
name = input("Enter name: ")
count = 0
def printname(name, count):
    print(name)
    count+=1
    if count == 5:
        return
    printname(name, count)

printname(name, count)

#%%
#2. Print Linearly from N to 1
n = int(input("Enter num:"))
def print_num(n):
    print(n)
    if n==1:
        return
    print_num(n-1)

print_num(n)

#%%
#3. Print Linearly from 1 to N
End = int(input("Enter num: "))
num = 1
def printnum(End, num):
    print(num)
    num +=1
    if num == End+1:
        return
    printnum(End, num)

printnum(End, num)

#%%
#4. Print numbers from N to 1 using backtracking
num = int(input("enter num: "))
i = 1
def back_num(num, i):
    if i>num:
        return
    back_num(num, i+1)
    print(i)

back_num(num, i)

#%%
#5. Print numbers from 1 to N using Backtracking
num = int(input("Enter num: "))
i = 1
def printnum(num, i):
    if num < i:
        return
    printnum(num-1, i)
    print(num)
printnum(num, i)

#%%
#Parameterised Recursion
#6. Print the sum of numbers from 1 to n
n = int(input("Enter num"))
i = 1
sum = 0
def total(n, sum, i):
    if i>n:
        print(sum)
        return
    total(n,sum + i, i+1)

total(n, sum, i)
#%%
#7. Print the sum of even numbers from 1 to n
n = int(input("Enter num"))
i = 0
sum = 0
def total_even(n, i, sum):
    if i>n:
        print(sum)
        return
    total_even(n, i+2, sum+i)
total_even(n, i, sum)