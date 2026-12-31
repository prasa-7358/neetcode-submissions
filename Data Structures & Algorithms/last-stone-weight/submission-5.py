class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stone=[-stones for stones in stones]
        heapq.heapify(stone)
        while len(stone)>1:
            y=-heapq.heappop(stone)
            x=-heapq.heappop(stone)
            if y!=x:
                heapq.heappush(stone,-(y-x))
        if stone:
            return -stone[0]
        return 0
