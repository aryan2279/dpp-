def minSubArrayLen(target, nums):
    l = sum_ = 0
    min_len = float('inf')
    for r in range(len(nums)):
        sum_ += nums[r]
        while sum_ >= target:
            min_len = min(min_len, r - l + 1)
            sum_ -= nums[l]
            l += 1
    return 0 if min_len == float('inf') else min_len
