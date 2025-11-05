australia = ["Sydney", "Perth", "Gold Coast", "Darwin"]
lucky_number = [2, 11, 5, 7, 9, 10]
australia.extend(lucky_number)

print(f"1 {australia.insert(1, "Perth")}")

print(f"2 australia.remove(9)")

print(australia)

print(f"4 {australia.index(2)}")

lucky_number.sort()
lucky_number.reverse()
lucky_number2 = lucky_number.copy()

print(lucky_number)
