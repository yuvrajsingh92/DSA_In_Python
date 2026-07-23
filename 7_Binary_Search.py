# ⁡⁢⁢⁢Write a program to find a element in an array using binary search⁡

# def BinarySearch(nums,target):
#     n=len(nums)
#     low=0
#     high=n-1

#     while low <= high:
#         mid=(low+high)//2

#         if nums[mid]==target:
#             return mid
#         elif nums[mid] < target:
#             low=mid+1
#         else:
#             high=mid-1
#     return -1
# nums=[2,4,6,7,9,11,18,19]
# print(BinarySearch(nums,6))

# Using Recursion

# def BinarySearch(nums,low,high):
#     target=6
#     if low>high:
#         return -1
#     mid=(low+high)//2

#     if nums[mid]==target:
#         return mid
#     elif nums[mid] < target:
#         return BinarySearch(nums,mid+1,high)
#     else:
#         return BinarySearch(nums,low,mid-1)
# nums=[2,4,6,7,9,11,18,19]
# print(BinarySearch(nums,0,len(nums)-1)) 

# ⁡⁢⁢⁡⁢⁢⁢Write a program to implement lower bond⁡

# Lower Bond
# def findLowerBond(nums):
#     n=len(nums)
#     low=0
#     high=len(nums)-1
#     target=6
#     lowerbond=n

#     while low <= high:
#         mid=(low+high)//2

#         if nums[mid]>=target:
#             lowerbond=mid
#             high=mid-1
#         else:
#             low=mid+1
#     return lowerbond
# nums=[1,1,1,2,3,3,5,6,7,7,7,9,12,13]
# print(findLowerBond(nums))

# ⁡⁢⁢⁢Upper bond⁡

# def FindupperBond(nums):
#     n=len(nums)
#     low=0
#     high=len(nums)-1
#     target=2
#     upper_bond=n

#     while low<=high:
#         mid=(low+high)//2

#         if nums[mid]>target:
#             upper_bond=mid
#             high=mid-1
#         else:
#             low=mid+1
#     return upper_bond
# nums=[1,1,1,2,3,3,5,6,7,7,7,9,12,13]
# print(FindupperBond(nums))

# ⁡⁢⁢⁢Write a program to return the index value of target element⁡

# def return_index(nums):
#     n=len(nums)
#     target=5
#     low=0
#     high=len(nums)-1
#     lb=n
#     while low<high:
#         mid=(low+high)//2

#         if nums[mid]==target:
#             return nums[mid]

#         elif nums[mid]>=target:
#             lb=mid
#             high=mid-1
#         else:
#             low=mid+1
#         return lb
#     return -1
# nums=[1,3,4,5,8,9,14,15,19,20,21]
# print(return_index(nums))

# ceil the floar

# def CeilTheFloar(nums):
#     n=len(nums)
#     target=6
#     floor=-1
#     ceil=-1
#     low=0
#     high=n-1

#     while low <= high:
#         mid=(low+high)//2
        
#         if  nums[mid]==target:
#             return [nums[mid],nums[mid]]

#         elif(nums[mid] > target):
#             ceil=nums[mid]
#             high=mid-1

#         else:
#             floor=nums[mid]
#             low=mid+1

#     return [floor,ceil]
# nums=[3,4,4,4,8,9,9,10,12,12,14,15]
# print(CeilTheFloar(nums))

# Write a program to find the first and last occurrence in array

# def FindFirstLast(nums):
#     n = len(nums)
#     target = 3
#     first_Occ = -1
#     last_Occ = -1 
    
#     low = 0
#     high = n - 1 
#     while low <= high:
#         mid = (low + high) // 2
#         if nums[mid] >= target:
#             if nums[mid] == target:
#                 first_Occ = mid
#             high = mid - 1
#         else: 
#             low = mid + 1

#     if first_Occ != -1:
#         low = 0
#         high = n - 1
#         while low <= high:
#             mid = (low + high) // 2
#             if nums[mid] <= target:
#                 if nums[mid] == target:
#                     last_Occ = mid
#                 low = mid + 1
#             else:
#                 high = mid - 1
                
#     return [first_Occ, last_Occ]

# nums = [1, 2, 3, 3, 3, 3, 3, 5, 6, 8, 9, 9, 10]
# print(FindFirstLast(nums))

# Write a program to count the occurrence of target value using binary sort

# def CountTarget(nums):
#     n=len(nums)
#     target=3
#     Lb=-1
#     UB=-1
#     low = 0
#     high= n-1

#     while low <= high :
#         mid = (low + high)//2
#         if nums[mid] >= target :
#             if nums[mid]==target:
#                 Lb=mid
#             high=mid-1
#         else :
#             low = mid +1
#     if Lb != -1:
#         low =0
#         high = n-1

#         while low <= high:
#             mid = (low + high)//2
#             if nums[mid]<=target:
#                 if nums[mid]==target:
#                     UB=mid
#                 low = mid +1 
#             else:
#                 high = mid -1
#     return [UB-Lb+1]
# nums = [1, 2, 3, 3, 3, 3, 3, 5, 6, 8, 9, 9, 10]
# print(CountTarget(nums))

