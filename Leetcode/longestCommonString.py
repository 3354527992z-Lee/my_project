
def longest_common_substring(strs):
    if not strs:  # 空列表直接返回空
        return ""
    
    # 以最短的字符串为基准（减少比较次数）
    shortest = min(strs, key=len)
    max_len = len(shortest)
    
    # 从最长可能的子串长度开始尝试
    for length in range(max_len, 0, -1):
        # 遍历最短字符串中所有长度为length的子串
        for i in range(max_len - length + 1):
            candidate = shortest[i:i+length]  # 候选子串
            # 检查所有字符串是否都包含这个候选子串
            if all(candidate in s for s in strs):
                return candidate
    
    return ""  # 没有公共子串时返回空