# Product of every element except itself, without division.
# Prefix products from the left, suffix products from the right.

def product_except_self(nums):
    result = [1] * len(nums)
    prefix = 1
    for i, n in enumerate(nums):
        result[i] = prefix
        prefix *= n
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result

if __name__ == '__main__':
    print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]
