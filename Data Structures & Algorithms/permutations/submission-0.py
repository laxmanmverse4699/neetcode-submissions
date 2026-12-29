class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        result = []

        def perm_items(current: List[int]):
            if len(current) == len(nums):
                result.append(current)
                return
            for i in range(len(nums)):
                if nums[i] not in current:
                    current.append(nums[i])
                    perm_items(current.copy())
                    current.pop()
        perm_items([])
        return result

                