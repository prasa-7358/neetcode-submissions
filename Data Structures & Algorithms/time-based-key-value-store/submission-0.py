class TimeMap:

    def __init__(self):
        self.mp=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mp[key].append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.mp:
            return ""
        arr=self.mp[key]
        low=0
        high=len(arr)-1
        ans=""
        while low<=high:
            mid=(low+high)//2
            if arr[mid][0]<=timestamp:
                ans=arr[mid][1]
                low=mid+1
            else:
                high=mid-1
        return ans

