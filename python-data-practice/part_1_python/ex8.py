numbers = [1, 2, 2, 3, 1, 4, 2, 5, 3, 1]
counts = {}
for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

print("Số lần xuất hiện:", counts)
max_count = 0
most_frequent = None
for num, count in counts.items():
    if count > max_count:
        max_count = count
        most_frequent = num

print(f"Phần tử xuất hiện nhiều nhất: {most_frequent} ({max_count} lần)")
