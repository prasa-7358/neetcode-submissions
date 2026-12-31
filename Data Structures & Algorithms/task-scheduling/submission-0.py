from _heapq import heapify
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        maxfreq=max(count.values())
        maxcount=list(count.values()).count(maxfreq)
        return max(len(tasks),(maxfreq-1)*(n+1)+maxcount)