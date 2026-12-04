def find_second_largest(numbers):
    numbers = sorted(set(numbers), reverse=True)
    if len(numbers) < 2:
        return None
    return numbers[1]


test_cases = [[10, 5, 8, 20, 15],[10, 20, 20, 10, 5],[7, 7, 7],[42],[],]

for nums in test_cases:
    result = find_second_largest(nums)
    if result is None:
        print(f"{nums} -> Không có giá trị lớn thứ hai (ít hơn 2 giá trị phân biệt)")
    else:
        print(f"{nums} -> Giá trị lớn thứ hai: {result}")
