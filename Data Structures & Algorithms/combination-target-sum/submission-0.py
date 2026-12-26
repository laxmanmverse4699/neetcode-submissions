class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(index, target, current):

            # Base case: target reached
            if target == 0:
                result.append(current.copy())
                return

            for i in range(index, len(nums)):

                # Pruning
                if nums[i] > target:
                    continue

                # Choose
                current.append(nums[i])

                # Explore (i, because reuse is allowed)
                backtrack(i, target - nums[i], current)

                # Backtrack (undo choice)
                current.pop()

        backtrack(0, target, [])
        return result