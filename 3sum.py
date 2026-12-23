# Brute force solution (this will give TLE error due to time complexity of O(n3))

# nums = [-1,0,1,2,-1,-4]
# n = len(nums)
# mySet = set()
# for i in range(0, n) :
#     for j in range(i+1, n) :
#         for k in range(j+1, n) :
#             if (nums[i] + nums[j] + nums[k] == 0) :
#                 temp = [nums[i], nums[j], nums[k]]
#                 temp.sort()
#                 mySet.add(tuple(temp))
# print([list(ans) for ans in mySet])



# Better soloution

# nums = [-1,0,1,2,-1,-4]
# n = len(nums)
# result = set() 
# for i in range(0, n) :
#     mySet = set()
#     for j in range(i+1, n) :
#         k = -(nums[i] + nums[j])
#         if k in mySet: 
#             temp = [nums[i], nums[j], k]
#             temp.sort()
#             result.add(tuple(temp))
#         mySet.add(nums[j])
# print([list(ans) for ans in result])



# Optimal solution

nums = [-1,0,1,2,-1,-4]
ans = []
n = len(nums)
nums.sort()
for i in range(n) :
    if i != 0 and nums[i] == nums[i-1]:
        continue
    j = i + 1
    k = n - 1
    while j < k :
        total = nums[i] + nums[j] + nums[k]
        if total < 0: 
            j += 1
        elif total > 0:
            k -= 1
        else :
            temp = [nums[i], nums[j], nums[k]]
            ans.append(temp)
            j += 1
            k -= 1
            while j < k and nums[j] == nums[j-1]:
                j += 1
            while j < k and nums[k] == nums[k + 1] :
                k -= 1
print(ans)