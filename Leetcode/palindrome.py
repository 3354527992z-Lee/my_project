class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x < 0:
            return False
        else:
            x = str(x)
            return x == x[::-1]
            
if __name__ == "__main__":
    try:
        target_input = input()
        palindrome = int(target_input)
        solution = Solution()
        
        result = solution.isPalindrome(palindrome)
        print(result)
    except  (IndexError, ValueError) as e:
        print(e)