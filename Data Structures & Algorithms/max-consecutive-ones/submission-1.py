class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

    
        maxCnt =0
        currsum = 0
        for n in nums:
            if n == 1:
                currsum+=1
            else:
                currsum = 0

            maxCnt = max(maxCnt,currsum)
        
        maxCnt = max(maxCnt,currsum) 
                
        return maxCnt