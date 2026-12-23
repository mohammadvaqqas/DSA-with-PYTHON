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

nums = [-1,0,1,2,-1,-4]
n = len(nums)
result = set() 
for i in range(0, n) :
    mySet = set()
    for j in range(i+1, n) :
        k = -(nums[i] + nums[j])
        if k in mySet: 
            temp = [nums[i], nums[j], k]
            temp.sort()
            result.add(tuple(temp))
        mySet.add(nums[j])
print([list(ans) for ans in result])