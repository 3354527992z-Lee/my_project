def twoSum(nums, target):
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

# 处理输入输出
if __name__ == "__main__":
    # 接收用户输入的数组
    nums_input = input("请输入数组（例如 [2,7,11,15]):")
    # 接收用户输入的目标值
    target_input = input("请输入目标值（例如 9):")
    
    # 将输入的字符串转换为实际的Python对象
    try:
        nums = eval(nums_input)
        target = int(target_input)
        
        # 检查输入是否符合要求
        if not isinstance(nums, list) or not all(isinstance(x, int) for x in nums):
            print("输入的数组格式不正确，请确保所有元素都是整数")
        else:
            # 调用函数并输出结果
            result = twoSum(nums, target)
            print(f"结果：{result}")
    except Exception as e:
        print(f"输入格式错误：{e}")



        
    