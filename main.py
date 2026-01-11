class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}

        for i, element in enumerate(nums):
            complement = target - element

            if complement in hashmap:
                return [hashmap[complement], i]

            hashmap[element] = i
