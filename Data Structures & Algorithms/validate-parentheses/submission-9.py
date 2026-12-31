class Solution:
    def isValid(self, s: str) -> bool:
        
        symbols = {
            ')':'(',
            '}':'{',
            ']':'['
        }

        stack = []

        for char in s :

            if char in symbols:
                if stack and symbols[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
           

        return stack == []
                