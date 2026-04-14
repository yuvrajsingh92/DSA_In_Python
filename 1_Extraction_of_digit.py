# ⁡⁢⁣⁡⁢⁣⁢Reverse the digits of a given number and print them⁡
# num=54321
# n=num

# while n>0:
#     last_digit=n%10
#     print(last_digit,end="")
#     n=n//10

# ⁡⁢⁣⁡⁢⁣⁢write a program to count the number of digits in a given number⁡

# num=54321
# count=0
# n=num
# while n>0:
#     count=count+1
#     n=n//10
# print("Number of digits:",count)

#⁡⁢⁣⁢ using maths module⁡

# from math import *  
# def count_digits(num):
#     return int(log10(num)) + 1
# num=54321
# print("Number of digits:",count_digits(num))  

# ⁡⁢⁣⁢Write a program to check whether a given number is a palindrome or not⁡

# num=12321
# n=num
# result=0
# while n>0:
#     last_digit=n%10
#     result=(result*10)+last_digit
#     n=n//10 
# if result==num:
#     print(num,"is a palindrome")
# else:
#     print(num,"is not a palindrome")        

# ⁡⁢⁣⁢Write a program to check whether a given number is an Armstrong number or not⁡

# n=153
# num=n
# result=0
# while n>0:
#     last_digit=n%10
#     result=result+last_digit**3
#     n=n//10
# if result==num:
#     print(num,"is an Armstrong number") 
# else:
#     print(num,"is not an Armstrong number")

# ⁡⁢⁣⁢write a program to check the factorial of a given number⁡

# ⁡⁢⁢⁢Method 1⁡

# result=[]
# num=19

# for i in range(1,num+1):
#     if num%i==0:
#         result.append(i)
# print("Factors of",num,"are:",result)

# ⁡⁢⁢⁢Method 2 (Optimal solution)⁡

# result=[]
# num=20
# for i in range(1,num//2): 
#     if num%i==0:
#         result.append(i)
# result.append(num)
# print("Factors of",num,"are:",result)

# ⁡⁢⁣⁢optimal solution to calculate factors⁡

# from math import sqrt
# result=[]
# num=36
# for i in range(1,int(sqrt(num))+1):
#     if num%i==0:
#         result.append(i)
#         if i!=num//i:
#             result.append(num//i)
# result.sort()
# print("Factors of",num,"are:",result)

