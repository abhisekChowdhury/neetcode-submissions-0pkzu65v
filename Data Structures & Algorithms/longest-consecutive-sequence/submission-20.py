class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        visited = set(nums)
        count = 0
        for num in visited:
            if num-1 not in visited:
                iterator = 1
                while num + iterator in visited:
                    iterator += 1
                count = max(iterator, count)
        return count