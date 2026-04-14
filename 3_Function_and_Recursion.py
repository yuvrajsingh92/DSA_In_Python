# ⁡⁢⁢⁢Recursion 
# ⁡⁢⁢⁢This type of recursion is called head recursion because before the function call the work is done

# count=0
# def func():
#     global count
#     if count ==4:
#         return 0
#     else:
#         print("Ayush")
#         count+=1
#         func()
# func()

# ⁡⁢⁢⁢Tail recusrion⁡ or ⁡⁢⁢⁢back-tracking⁡

# This function is called tail Recursion because the function get excuted first 

# count=0

# def func():
#     global count
#     if count == 4:
#         return 0
#     count+=1
#     func()
#     print("Ayush")
# func()

# ⁡⁢⁢⁢Recursion using parameters⁡

# def func(x,n):
#     if n == 0:
#         return 0
#     print(x)
#     func(x,n-1)
# func(15,4)

# def func(x,n):
#     if x > n:
#         return 0
#     print(x)
#     func(x+1,n)
# func(1,5)

# def func(i,n):
#     if i > n:
#         return
#     func(i+1,n)
#     print(i)
# func(1,10)


# ⁡⁢⁢⁢Parameterized and Functional Recursion⁡

# ⁡⁢⁢⁢Print sum of 1 to N numbers (parameterized Recursion) 

# def func(sum,i,n):
#     if i > n:
#         print(sum)
#         return 0
#     func(sum+i,i+1,n)
# func(0,1,10)

# ⁡⁢⁢⁢Print sum of 1 to N numbers (Functional Recursion)⁡

# def func(n):
#     if n==1:
#         return 1
#     return n+func(n-1)
# func(10)

# ⁡⁢⁢⁢Write a program to find factorial of number⁡

# def func(n):
#     if n==0 or n==1:
#         return 1
#     return n * func(n-1)

# print(func(5))

# ⁡⁢⁢⁢Reversing an array⁡

# def func(nums,left,right):
#     if left>=right:
#         return
#     nums[left],nums[right]=nums[right],nums[left]
#     func(nums,left+1,right-1)

# nums = [1,2,3,4,7,6,5,8,9,10]

# func(nums,0,len(nums)-1)

# print(nums)


# ⁡⁢⁢⁢Cheak whether the string is palindrome or not using recursion and loops⁡


# def palindrome_str(s,left,right):
#     if left>right:
#         return True
#     if s[left]!=s[right]:
#         return False
#     return palindrome_str(s,left+1,right-1)
# s="NITIN"
# print(palindrome_str(s,0,len(s)-1))

# ⁡⁢⁢⁢Write a program to find fibonacci number⁡

# def fibonacci(n):
#     if n==0 or n==1:
#         return n
#     return fibonacci(n-1) + fibonacci(n-2)
# print(fibonacci(10))

