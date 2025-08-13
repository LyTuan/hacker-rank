def max_subarray_sum(nums):
    max_sum = nums[0]
    current_sum = nums[0]

    for num in nums:
        current_sum = max(num, num + current_sum)
        max_sum = max(max_sum, current_sum)

    return max_sum