# ⁡⁢⁢⁢Write a program to fetch the element of a 2-D Array⁡

# nums=[[5,20,3,],
#       [7,-10,9],
#       [1,-52,6]]
# rows=len(nums)
# cols=len(nums[0])

# for i in range(0,rows):
#     for j in range(0,cols):
#         print(nums[i][j],end=" ")
#     print()

# ⁡⁢⁢⁢Write a program to print the upper triangle of the martix⁡

# nums=[[5,20,3,],
#       [7,-10,9],
#       [1,-52,6]]
# row=len(nums)
# cols=len(nums[0])

# for i in range(0,row):
#     for j in range(0,cols):
#         if j>=i:
#             print(nums[i][j],end=" ")
#         else:
#             print("*",end=" ")
#     print()

# ⁡⁢⁢⁢Write a program to print the lower triangle of the martix⁡

# nums=[[5,20,3],
#     [7,-10,9],
#     [1,-52,6]]

# rows=len(nums)
# cols=len(nums[0])

# for i in range(0,rows):
#     for j in range(0,cols):
#         if i>=j:
#             print(nums[i][j],end=" ")
#         else:
#             print(" *",end="  ")
#     print()

# ⁡⁢⁢⁢Write a program to print the diagonal of the matrix⁡

# nums=[[5,20,3,],
#       [7,-10,9],
#       [1,-52,6]]

# rows=len(nums)
# cols=len(nums[0])

# for i in range(0,rows):
#     for j in range(0,cols):
#         if i==j:
#             print(nums[i][j],end=" ")
#         else:
#             print("*",end=" ")
#     print()

# ⁡⁢⁢⁢write a program to print the other side of matrix⁡

# nums=[[5,20,3,],
#       [7,-10,9],
#       [1,-52,6]
#       ]

# rows=len(nums)
# cols=len(nums[0])

# for i in range(0,rows):
#     for j in range(0,cols):
#         if i+j==2:
#             print(nums[i][j],end=" ")
#         else:
#             print("*",end=" ")
#     print()

# ⁡⁢⁢⁢Write a program to transpose a matrix⁡

# nums=[[5,20,3,],
#       [7,-10,9],
#       [1,-52,6]]

# rows=len(nums)
# cols=len(nums[0])
# result=[[0]*rows for _ in range(cols)]

# for i in range(0,rows):
#     for j in range(0,cols):
#         result[j][i]=nums[i][j]
# print(result)

# ⁡⁢⁢⁢Write a program to set the matrix zeros⁡


# def mark_infinity(nums, rows, cols):
#     r = len(nums)
#     c = len(nums[0])

#     for i in range(r):
#         if nums[i][cols] != 0:
#             nums[i][cols] = float("-inf")

#     for j in range(c):
#         if nums[rows][j] != 0:
#             nums[rows][j] = float("-inf")   


# def set_zeros(nums):
#     r = len(nums)
#     c = len(nums[0])

#     for i in range(r):
#         for j in range(c):
#             if nums[i][j] == 0:
#                 mark_infinity(nums, i, j)

#     for i in range(r):
#         for j in range(c):
#             if nums[i][j] == float("-inf"):
#                 nums[i][j] = 0


# nums = [[7,9,2,3],
#         [20,8,0,10],
#         [29,0,-10,5],
#         [4,14,6,7]]

# set_zeros(nums)
# print(nums)

# Optimal Solution

# nums = [[7,9,2,3],
#         [20,8,0,10],
#         [29,0,-10,5],
#         [4,14,6,7]]

# rows=len(nums)
# cols=len(nums[0])

# rolltrack=[0 for _ in range(rows)]
# coltrack=[0 for _ in range(cols)]

# for i in range(0,rows):
#     for j in range(0,cols):
#         if nums[i][j]==0:
#             rolltrack[i]=-1
#             coltrack[j]=-1

# for i in range(0,rows):
#     for j in range(0,cols):
#         if rolltrack[i]==-1 or coltrack[j]==-1:
#             nums[i][j]=0
# print(nums)

# ⁡⁢⁢⁢Write a program to rotate the martix by 90 degree⁡

# nums=[[1,2,3,4],
#       [5,6,7,8,],
#       [9,10,11,12],
#       [13,14,15,16]
#       ]

# rows=len(nums)
# cols=len(nums[0])

# result=[[0]*rows for _ in range(cols)]
# n=rows

# for i in range(0,rows):
#     for j in range(0,cols):
#         result[j][(n-1)-i]=nums[i][j]
# print(result)

# Optimal Solution

# nums=[[1,2,3,4],
#       [5,6,7,8,],
#       [9,10,11,12],
#       [13,14,15,16]
#       ]

# rows=len(nums)
# cols=len(nums[0])
# result=[[0]*rows for _ in range(cols)]
# n=rows
# for i in range(0,n-1):
#     for j in range(i+1,n):
#         nums[i][j],nums[j][i]=nums[j][i],nums[i][j]
# for i in range(0,n):
#     nums[i].reverse()
# print(nums)

# ⁡⁢⁢⁢Write a program to print spiral matrix⁡


# nums=[[1,2,3,4,5,6],
#       [20,21,22,23,24,7],
#       [19,32,33,34,25,8],
#       [18,31,36,35,26,9],
#       [17,30,29,28,27,10],
#       [16,15,14,13,12,11]]

# result=[]

# left,top=0,0
# bottom,right=len(nums)-1,len(nums[0])-1

# while top<=bottom and left <=right:
#     for i in range(left,right+1):
#         result.append(nums[top][i])
#     top+=1
#     for j in range(top,bottom+1):
#         result.append(nums[j][right])
#     right-=1
#     for k in range(right,left-1,-1):
#         result.append(nums[bottom][k])
#     bottom-=1
#     for l in range(bottom,top-1,-1):
#         result.append(nums[l][left])
#     left+=1
# print(result)

# ⁡⁢⁢⁢Write a program to calculate 3Sum⁡

# Brute force
# nums=[-1,0,1,2,-1,-4]
# n=len(nums)
# myset=set()

# for i in range(0,n):
#     for j in range(i+1,n):
#         for k in range(j+1,n):
#             if nums[i]+nums[j]+nums[k]==0:
#                 temp=[nums[i],nums[j],nums[k]]
#                 temp.sort()
#                 myset.add(tuple(temp))

# print(myset)

# Better Solution

# nums=[-1,0,1,2,-1,-4]
# n=len(nums)
# result=set()

# for i in range(0,n):
#     my_set=set()
#     for j in range(i+1,n):
#         third=-(nums[i]+nums[j])
#         if third in my_set:
#             temp=[nums[i],nums[j],third]
#             temp.sort()
#             result.add(tuple(temp))
#         my_set.add(nums[j])
# print(result)

# ⁡⁢⁢⁢Write a program for 4Sum⁡
# Brute force

# nums=[1,0,-1,0,-2,2,5,9]

# if len(nums)<4:
#     print("Shot array")
# n=len(nums)
# target=0
# my_set=set()

# for i in range(0,n):
#     for j in range(i+1,n):
#         for k in range(j+1,n):
#             for l in range(k+1,n):
#                 total=nums[i]+nums[j]+nums[k]+nums[l]
#                 if total==target:
#                     temp=[nums[i],nums[j],nums[k],nums[l]]
#                     temp.sort()
#                     my_set.add(tuple(temp))
# result=[]
# for ans in my_set:
#     result.append(list(ans))
# print(result)


# Better Solution

# nums=[1,0,-1,5,-2,2,0,9]
# n=len(nums)
# my_set=set()
# target=0

# for i in range(0,n):
#     for j in range(i+1,n):
#         hash_set=set()
#         for k in range(j+1,n):
#             fourth=target-(nums[i]+nums[j]+nums[k])
#             if fourth in hash_set:
#                 temp=[nums[i],nums[j],nums[k],fourth]
#                 temp.sort()
#                 my_set.add(tuple(temp))
#             hash_set.add(nums[k])
# result=[]
# for ans in my_set:
#     result.append(list(ans))
# print(result)