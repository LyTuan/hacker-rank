def two_sum_o_n_2(nums, target):
    for i in range(len(nums)):
        for j in range(len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None


def two_sum_o_n(nums, target):
    lookup = {}
    for i in range(len(nums)):
        diff = target - nums[i]
        if diff in lookup:
            return [lookup[diff], i]
        lookup[nums[i]] = i
    return None
