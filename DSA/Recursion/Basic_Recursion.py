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
end = int(input("Enter end num: "))
start = int(input("Enter start num: "))
def backnum(start, end):
    if start > end:
        return
    backnum(start + 1, end)
    print(start)

backnum(start, end)