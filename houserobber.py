def robLinear(nums):
    prev = curr = 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr

def rob(nums):
    if not nums: return 0
    if len(nums) == 1: return nums[0]
    return max(robLinear(nums[:-1]), robLinear(nums[1:]))
