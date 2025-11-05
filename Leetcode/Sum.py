class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        num_map  = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i 
        return[]
    
if __name__ == "__main__":
    nums_input = input("please enter a list: ")
    target_input = input("Enter a target: ")

    try:
        # 
        nums = eval(nums_input)
        target = int(target_input)
        solution = Solution()
        result = solution.twoSum(nums, target)
        print(result)

    except Exception as e:
        print(f"{e}")





        