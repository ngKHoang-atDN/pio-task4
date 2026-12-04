scores = [7.5, 8.0, 6.5, 9.0, 5.5, 8.5, 7.0, 9.5]
avg_score = sum(scores) / len(scores)
max_score = max(scores)
min_score = min(scores)
sorted_scores = sorted(scores)
count_ge_8 = sum(1 for s in scores if s >= 8)
scores_ge_7 = [s for s in scores if s >= 7]
print(f"Điểm trung bình: {avg_score:.2f}")
print("Điểm cao nhất:", max_score)
print("Điểm thấp nhất:", min_score)
print("Danh sách tăng dần:", sorted_scores)
print("Số điểm từ 8 trở lên:", count_ge_8)
print("Các điểm >= 7:", scores_ge_7)
