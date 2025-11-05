def sum_even(numbers): 
# 测试：sum_even([1,3,4,6]) → 10
    count = 0
    for i in numbers:
        if i % 2 == 0:
            count += i
    return count

sum_test = [1, 2, 3, 4, 5, 6]
print(sum_even(sum_test))

