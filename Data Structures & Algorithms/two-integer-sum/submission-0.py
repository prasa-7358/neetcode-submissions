class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       arr=nums
       for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]+arr[j]==target:
                return [i,j]