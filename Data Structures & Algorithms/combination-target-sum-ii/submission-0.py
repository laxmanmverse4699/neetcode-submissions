class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        result = []
        candidates.sort()
        def find_combination_sum2(current: List[int], index: int, temp_sum: int)-> None:

            

            for i in range(index, len(candidates)):
                if i > index and candidates[i] == candidates[i - 1]:
                    continue
                temp = candidates[i] + temp_sum
                if temp > target:
                    break
                elif temp < target:
                    current.append(candidates[i])
                    find_combination_sum2(current.copy(), i+1, temp)
                    current.pop()
                else:
                    current.append(candidates[i])
                    result.append(current.copy())
                    current.pop()
                    return
        find_combination_sum2([], 0, 0)
        return result