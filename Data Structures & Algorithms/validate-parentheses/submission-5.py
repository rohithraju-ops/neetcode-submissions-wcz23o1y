class Solution:
    def isValid(self, s: str) -> bool:
        mapped = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        seen = []
        for bracket in s:
            if bracket in mapped:
                if not seen or seen.pop() != mapped[bracket]:
                    return False 
            else:
                seen.append(bracket)
        
        return not seen 
        