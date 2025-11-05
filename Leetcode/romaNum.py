class Solution:
    def romanToInt(self, s:str):
        """
        :type s: str
        :rtype: int
        """
        roman_map = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000,
        }
        s = s.strip('"')
        total = 0
        n = len(s)
        for i in range(n):
            # 当第i个数不是最后一个的时候，比较它的下一个数的大小
            # i < n-1 确保最大访问列表边界s[n-1],否则访问s[n]将导致indexError
            if i < n-1 and roman_map[s[i]] < roman_map[s[i+1]]:
                total -= roman_map[s[i]]
            else:
                total += roman_map[s[i]]
        return total
    