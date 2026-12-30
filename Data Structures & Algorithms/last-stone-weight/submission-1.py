class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            x = - stones[0]
            heapq.heappop(stones)
            y = -  stones[0]
            heapq.heappop(stones)
            print(x, y)
            if x != y:
                heapq.heappush(stones, -(x-y))
        if len(stones) > 0:
            return - stones[0]
        return 0


        