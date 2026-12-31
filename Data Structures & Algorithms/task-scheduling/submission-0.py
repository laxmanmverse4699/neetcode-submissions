class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count_alphabets = Counter(tasks)
        heap = []
        cooldown = deque()
        for item, count in count_alphabets.items():
            heapq.heappush(heap, (-count, item))

        time = 0
        while heap or cooldown:
            time += 1
            if heap:
                count, item =  heap[0]
                heapq.heappop(heap)
                count += 1
                if count < 0:
                    cooldown.append((count, item, time + n))
            if cooldown and cooldown[0][2] == time:
                count, item, available_time = cooldown.popleft()
                heapq.heappush(heap, (count, item))

        return time

            
        
