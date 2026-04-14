# ⁡⁢⁣⁢write a program for frequency mapping in dictionary⁡

# ⁡⁢⁢⁢Method1⁡

# nums=[1,2,2,3,4,4,4,5,1,6,7,8,8,9,9,9,9]
# freq_map={}
# for i in range(0,len(nums)):
#     if nums[i] in freq_map:
#         freq_map[nums[i]]+=1
#     else:
#         freq_map[nums[i]]=1
# print(f'freq_map = {freq_map}')
# print(f'freq_map of 1 is {freq_map.get(1)}')

# ⁡⁢⁢⁢Method2⁡

# nums=[1,2,2,3,4,4,4,5,1,6,7,8,8,9,9,9,9]
# freq_map={}
# n=len(nums)
# for i in range(0,n):
#     freq_map[nums[i]]=freq_map.get(nums[i],0)+1

# print(freq_map)

# ⁡⁢⁣⁢Understanding hashing basics(list,dict and set)⁡
#⁡⁢⁢⁢ Method 1⁡ ⁡⁢⁢⁢(List)⁡

# n=[5,3,2,2,1,5,5,7,5,10]
# m=[10,111,1,9,5,67,2]  

# for i in m:
#     count=0
#     for j in n:
#         if j==i:
#             count+=1
#     print(count)

# ⁡⁢⁢⁢Method 2 (List) (Optimal)⁡
# n=[5,3,2,2,1,5,5,7,5,10]
# m=[10,111,1,9,5,67,2]  

# hash_list=[0]*11

# for i in n:
#     hash_list[i]+=1
# for j in m:
#     if j<0 or j>10:
#         print(0)
#     else:
#         print(hash_list[i])
# print(hash_list)

# ⁡⁢⁢⁢Hasing using dictionary⁡

# n=[5,3,2,2,1,5,5,7,5,10]
# m=[10,111,1,9,5,67,2]

# freq_map={}

# for i in n:
#     if i in freq_map:
#         freq_map[i]+=1
#     else:
#         freq_map[i]=1
# for j in m:
#     if j in freq_map:
#         print(freq_map[j])
#     else:
#         print(0)

# ⁡⁢⁢⁢Character hashing 

# s="azyxyyzaaaa"
# q=["d","a","y","x"]

# freq_char={}
# for ch in s:
#     if ch in freq_char:
#         freq_char[ch]+=1
#     else:
#         freq_char[ch]=1
# print(freq_char)
