# ⁡⁢⁣⁣Write a program to sort an array using Selection sort⁡

# def selection_sort(nums):
#     n=len(nums)
#     for i in range(0,n):
#         min_index=i
#         for j in range(i+1,n):
#             if nums[j]<nums[min_index]:
#                 min_index=j
#         nums[i],nums[min_index]=nums[min_index],nums[i]
# nums=[5,6,4,2,8,3,7,9,10,1]
# selection_sort(nums)
# print(nums)

# ⁡⁢⁣⁣⁡⁢⁣⁣Write a program to sort an array using Bubble sort⁡

# def bubble_sort(nums):
#     n=len(nums)
#     for i in range(n-2,-1,-1):
#         for j in range(0,i+1):
#             if nums[j]> nums[j+1]:
#                 nums[j],nums[j+1]=nums[j+1],nums[j]

# nums=[10,9,8,7,6,5,4,3,2,1]
# bubble_sort(nums)
# print(nums)

# ⁡⁢⁣⁡⁢⁣⁣Write a program to sort an array using Bubble Sort (Optimal Solution)⁡

# def bubble_sort(nums):
#     n=len(nums)
#     for i in range(n-2,-1,-1):
#         is_swap=False
#         for j in range(0,i+1):
#             if nums[j]> nums[j+1]:
#                 nums[j],nums[j+1]=nums[j+1],nums[j]
#         is_swap=True
#         if is_swap==False:
#             break

# nums=[10,9,8,7,6,5,4,3,2,1]
# bubble_sort(nums)
# print(nums)

# ⁡⁢⁣⁣Write a program to sort an array using insertion sort⁡

# def insertion_sort(nums):
#     n=len(nums)
#     for i in range(1,n):
#         key=nums[i]
#         j=i-1

#         while j>=0 and nums[j]>key:
#             nums[j+1]=nums[j]
#             j-=1
#         nums[j+1]=key
# nums=[3,5,6,4,8,9,10,7,1]
# insertion_sort(nums)
# print(nums)

# ⁡⁢⁣⁣Write a program to sort an array using merge sort⁡

# def merge_array(left,right):
#     result=[]
#     i,j=0,0
#     n,m=len(left),len(right)

#     while i<n and j<m:
#         if left[i] <=right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1

#     if i<n:
#         while i<n:
#             result.append(left[i])
#             i+=1
#     if j<m:
#         while j<m:
#             result.append(right[j])
#             j+=1
#     return result

# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr
#     mid=len(arr)//2
#     left_half=arr[:mid]
#     right_half=arr[mid:]
#     left_half=merge_sort(left_half)
#     right_half=merge_sort(right_half)
#     return merge_array(left_half,right_half)

# arr = [38, 27, 43, 3, 9, 82, 10]

# sorted_arr = merge_sort(arr)
# print(sorted_arr)

# ⁡⁢⁣⁣Write a program to sort an array using quick sort⁡

# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     pivot = arr[-1]
#     left = []
#     right = []

#     for i in range(len(arr) - 1):
#         if arr[i] < pivot:
#             left.append(arr[i])
#         else:
#             right.append(arr[i])

#     return quick_sort(left) + [pivot] + quick_sort(right)


# arr = [10, 7, 8, 9, 1, 5]
# sorted_arr = quick_sort(arr)
# print(sorted_arr)



# def partition(arr, low, high):
#     pivot = arr[high]
#     i = low - 1

#     for j in range(low, high):
#         if arr[j] < pivot:
#             i += 1
#             arr[i], arr[j] = arr[j], arr[i]

#     arr[i+1], arr[high] = arr[high], arr[i+1]
#     return i + 1


# def quick_sort(arr, low, high):
#     if low < high:
#         pi = partition(arr, low, high)
#         quick_sort(arr, low, pi - 1)
#         quick_sort(arr, pi + 1, high)


# arr = [10, 7, 8, 9, 1, 5]
# quick_sort(arr, 0, len(arr) - 1)
# print(arr)


