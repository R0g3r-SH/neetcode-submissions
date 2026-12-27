class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)
        stack = [] # pair [temp,idx]

        for idx , temp in enumerate(temperatures):
            
            while stack and temp > stack[-1][0]:
                
                stackTemp,stackidx = stack.pop()
                res[stackidx] = idx - stackidx

            stack.append([temp,idx])

        return res