def find_miss_number(nums):
    n = len(nums) + 1
    total = n * (n + 1) // 2
    miss_number = total - sum(nums)
    return miss_number

def find_miss_number_use_xor(nums):
    n = len(nums) + 1
    xor_total = 0
    for i in range(1, n+1):
        xor_total ^= i
    for num in nums:
        xor_total ^= num
    return xor_total