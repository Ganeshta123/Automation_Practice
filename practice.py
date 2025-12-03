nums=[0,1,0,3,12]
p=0
for i in nums:
    if i != 0:
        nums[p]=i
        p= p+1

while p < len(nums):
    nums[p]=0
    p=p+1
print(nums)