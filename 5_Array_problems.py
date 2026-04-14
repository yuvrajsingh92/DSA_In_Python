# ⁡⁢⁢⁢Write a program to find the largest element in the array ⁡

# ⁡⁢⁢⁢Clean and DSA style⁡

# nums=[55,32,-97,99,3,67]
# largest=nums[0]
# for i in nums:
#     if i>largest:
#         largest=i
# print(largest)

# ⁡⁢⁢⁢Optimal solution⁡

# nums=[55,32,-97,99,3,67]
# largest=nums[0]
# n=len(nums)

# for i in range(0,n):
#     largest=max(largest,nums[i])

# print(largest)

# ⁡⁢⁢⁢Write a program to find second largest element in a list⁡

# ⁡⁣⁣⁢Brute force solution not optimal⁡

# nums=[55,32,-97,99,3,67]
# nums.sort()
# second_largest=nums[-2]
# print(second_largest)


# ⁡⁢⁢⁢Write a program to find second largest element without sorting⁡

# ⁡⁢⁢⁢Optimal solution⁡

# nums=[55,32,-97,-55,45,32,88,21]
# largest=float("-inf")
# s_largest=float("-inf")
# n=len(nums)

# for i in range(0,n):
#     largest=max(largest,nums[i])
# for i in range(0,n):
#     if nums[i]>s_largest and nums[i]!=largest:
#         s_largest=nums[i]
# print(s_largest)

# ⁡⁢⁢⁢Optimal solution and Less time complexity⁡

# nums=[55,32,-97,-55,45,32,88,21]
# n=len(nums)
# largest=float("-inf")
# s_largest=float("-inf")

# for i in range(0,n):
#     if nums[i]>largest:
#         s_largest=largest
#         largest=nums[i]
#     elif nums[i]>s_largest and nums[i]!=largest:
#         s_largest=nums[i]
# print(s_largest)

# ⁡⁢⁢⁢Write a program to check if an array is sorted or not⁡

# def sorted_array(nums):
#     n=len(nums)
#     for i in range(0,n-1):
#         if nums[i]>nums[i+1]:
#             return False
#     return True
# nums=[1,2,5,8,3,10,14,15]
# print(sorted_array(nums))

# ⁡⁢⁢⁢Write a program to remove dulicates from sorted array⁡

# nums=[1,1,1,2,2,2,3,3,3,4,4,4,5,5]
# freq_map={}
# n=len(nums)

# for i in range(0,n):
#     freq_map[nums[i]]=0

# j=0
# for k in freq_map:
#     nums[j]=k
#     j+=1
# print(j)

# ⁡⁢⁢⁢Optimal solution⁡

# def remove_duplicates(nums):
#     n=len(nums)
#     i=0
#     j=i+1

#     while j<n:
#         if nums[j]!=nums[i]:
#             i+=1
#             nums[j],nums[i]=nums[i],nums[j]
#         j+=1
#     return i+1

# nums=[1,1,1,2,2,2,3,3,3,4,4,4,5,5]
# print(remove_duplicates(nums))
# print(nums)

# ⁡⁢⁢⁢Write a program to rotate a array by 1 place⁡


# nums = [5,2,3,9,0,6,10,7]
# nums[:] = nums[-1:] + nums[:-1]
# print(nums)

# ⁡⁢⁢⁢Optimal solution⁡

# nums = [5,2,3,9,0,6,10,7]
# n=len(nums)
# temp=nums[n-1]

# for i in range(n-2,-1,-1):
#     nums[i+1]=nums[i]
# nums[0]=temp
# print(nums)

# ⁡⁢⁢⁢Write a program to rotate a array by k place⁡

# nums = [5,2,3,9,0,6,10,7]
# n=len(nums)
# k=int(input("Enter k value :"))

# for _ in range(0,k):
#     e=nums.pop()
#     nums.insert(0,e)
# print(nums)

# ⁡⁢⁢⁢⁡⁢⁢⁢Another Brute force solution⁡

# nums = [5,2,3,9,0,6,10,7]
# n=len(nums)
# k=int(input("Enter k value :"))
# rotation=k%n

# for _ in  range(0,rotation):
#     e=nums.pop()
#     nums.insert(0,e)
# print(nums)

# ⁡⁢⁢⁢Better solution⁡

# nums = [5,-2,3,9,0,6,10,7]
# n = len(nums)
# k = int(input("Enter k value :"))

# rotation = k % n 

# nums[:] = nums[n-rotation:] + nums[:n-rotation]
# print(nums)

# ⁡⁢⁢⁢Optimal solution⁡


# def reverse(nums, left, right):
#     while left < right:
#         nums[left], nums[right] = nums[right], nums[left]
#         left += 1
#         right -= 1

# nums = [5,-2,3,9,0,6,10,7]
# n = len(nums)
# reverse(nums, 0, n-1)
# print(nums)

# ⁡⁢⁢⁢Write a program to moves zeros at the end⁡

# ⁡⁢⁢⁢Brute⁡

# nums = [1,0,2,0,3,4,0,5]
# n = len(nums)
# temp = []

# for i in range(n):
#     if nums[i] != 0:
#         temp.append(nums[i])

# nz = len(temp)

# for j in range(nz):
#     nums[j] = temp[j]

# for x in range(nz, n):
#     nums[x] = 0

# print(nums)

# ⁡⁢⁢⁢Better Solution⁡

# nums = [1,0,2,0,3,4,0,5]
# n=len(nums)

# for i in range(0,n):
#     if nums[i]==0:
#         for j in range(i+1,n):
#             nums[j],nums[i]=nums[i],nums[j]
#             i+=1
#             j+=1
# print(nums)

# ⁡⁢⁢⁢Write a program to search an element and return it index value⁡

# nums=[5,3,9,8,1,6,4,-10,-100]
# target=-100

# for i in range(0,len(nums)):
#     if nums[i]==target:
#         print(i)
#     else:
#         print("Invalid target")

# ⁡⁢⁢⁢Merging 2 sorted array without duplicates⁡
# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]

# result = list(set(a + b))
# print(result)

# ⁡⁢⁢⁢Optimal Solution⁡

# a=[1,2,3,4,5]
# b=[3,4,5,6,6]

# result=[]

# for i in a:
#     if i not in result:
#         result.append(i)

# for j in b:
#     if j not in result:
#         result.append(j)
# print(result)

# ⁡⁢⁢⁢Write a program to find the missing number form an array⁡

# nums=[10,5,8,2,4,9]
# n=len(nums)
# max_val=max(nums)
# for i in range(1,max_val+1):
#     if i not in nums:
#         print(i)

# ⁡⁢⁢⁢Optimal Solution⁡

# nums=[1,2,3,4,5,7,9]
# n=len(nums)
# freq_map={}
# max_val=max(nums)
# for i in range(1,max_val+1):
#     freq_map[i]=0

# for j in range(0,n):
#     if nums[j] in freq_map:
#         freq_map[nums[j]]+=1

# for k,v in freq_map.items():
#     if v==0:
#         print(k)

# ⁡⁢⁢⁢Write a program to find max consecutive one⁡

# nums = [1, 1, 0, 1, 1, 1, 0, 1 ,1 ,1 ,1]
# count=0
# max_count=0

# for i in range(0,len(nums)):
#     if nums[i]==1:
#         count+=1
#     else:
#         max_count=max(max_count,count)
#         count=0
# max_count=max(count,max_count)
# print(max_count)

# ⁡⁢⁢⁢⁡⁢⁢⁢Write a program to sum two number and get the target value and retrun the index⁡

# nums=[5,9,1,2,4,15,6,3]
# target=13

# for i in range(0,len(nums)):
#     for j in range(i+1,len(nums)):
#         if nums[i]+nums[j]==target:
#             print(i,j)


# ⁡⁢⁢⁢Optimal Solution⁡

# def two_sum(nums):
#     freq_map={}
#     target=13
#     for i in range(0,len(nums)):
#         remaining=target-nums[i]
#         if remaining in freq_map:
#             return [freq_map[remaining],i]
#         freq_map[nums[i]]=i
# nums=[5,9,1,2,4,15,6,3]
# print(two_sum(nums))

# ⁡⁢⁢⁢Write a program to find maximam of subarrays⁡

# nums=[-2,1,3,4,-1,2,1,-5,4]
# n=len(nums)
# maxi=float("-inf")
# for i in range(0,n):
#     sum=0
#     for j in range(i,n):
#         sum=sum+nums[j]
#         maxi=max(sum,maxi)
# print(maxi)

# ⁡⁢⁢⁢Optimal Solution⁡

# nums=[-2,1,3,4,-1,2,1,-5,4]
# n=len(nums)
# sum=0
# maximum=float("-inf")

# for i in range(0,n):
#     sum=sum+nums[i]
#     maximum=max(maximum,sum)
#     if sum<0:
#         sum=0
# print(maximum)

# ⁡⁢⁢⁢Write a program to buy and sell the stocks⁡

# stock_price=[7,2,1,5,6,4,8]
# n=len(stock_price)
# maximum_profit=0

# for i in range(0,n):
#     for j in range(i+1,n):
#         if stock_price[j]>stock_price[i]:
#             p=stock_price[j]-stock_price[i]
#             maximum_profit=max(p,maximum_profit)
# print(maximum_profit)

# ⁡⁢⁢⁢Optimal Solution⁡

# stock_price=[7,2,1,5,6,4,8]
# n=len(stock_price)
# maximum_profit=0
# minumum_price=float("inf")

# for i in range(0,n):
#     minumum_price=min(minumum_price,stock_price[i])
#     maximum_profit=max(maximum_profit,stock_price[i]-minumum_price)
# print(maximum_profit)

# ⁡⁢⁢⁢Write a program to arrange an array by sing⁡

# nums=[5,10,-3,-1,-10,6]
# n=len(nums)
# pos=[]
# neg=[]

# for i in range(0,n):
#     if nums[i]>=0:
#         pos.append(nums[i])
#     else:
#         neg.append(nums[i])

# for j in range(0,len(pos)):
#     nums[2*j]=pos[j]
#     nums[(2*j)+1]=neg[j]
# print(nums)

# ⁡⁢⁢⁢Optimal solution⁡

# nums=[5,10,-3,-1,-10,6]
# n=len(nums)
# result=[0]*n
# pos_index,neg_index=0,1

# for i in range(0,n):
#     if nums[i]>=0:
#         result[pos_index]=nums[i]
#         pos_index+=2
#     else:
#         result[neg_index]=nums[i]
#         neg_index+=2
# print(result)

# ⁡⁢⁢⁢Write a program to count the longest consecutive sequnce⁡

# nums=[1,99,101,98,2,5,3,100]
# n=len(nums)
# max_count=0
# for i in range(0,n):
#     m=nums[i]
#     count=1
#     while m+1 in nums:
#         count+=1
#         m=m+1
#     max_count=max(max_count,count)
# print(max_count)