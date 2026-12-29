class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        def backtracking(index, current):
            result.append(current.copy())

            for i in range(index, len(nums)):
                # Skip duplicates at the same recursion level
                if i > index and nums[i] == nums[i-1]:
                    continue

                current.append(nums[i])
                backtracking(i + 1, current)
                current.pop()

        backtracking(0, [])
        return result