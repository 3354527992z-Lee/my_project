class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        shortest = min(strs, key=len)
        len = len(strs)
        for i in range(len(shortest)):
            char = shortest[i]
            for j in strs:
                if j[i] != char:
                    return shortest[:i]
        return shortest
                
solution = Solution()
strs = [
    "float",
    "fly",
    "flx"
]
result = solution.longestCommonPrefix(strs)
print(result)