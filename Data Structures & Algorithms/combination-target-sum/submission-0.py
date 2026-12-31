class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
       ans=[]
       path=[]
       def backtrack(index,target):
        if target==0:
            ans.append(path.copy())
            return 0
        if target<0:
            return
        if index==len(nums):
            return 
        path.append(nums[index])
        backtrack(index,target-nums[index])
        path.pop()
        backtrack(index+1,target)
       
        
       backtrack(0,target)
       return ans
