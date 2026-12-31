class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def distance(point: list[int])-> int:
            return (point[0])**2 + (point[1])**2

        heap = []
        for point in points:
            dist = distance(point)
            heapq.heappush(heap, (-dist, point))
            if len(heap) > k:
                heapq.heappop(heap)
        return [item[1] for item in heap]
        