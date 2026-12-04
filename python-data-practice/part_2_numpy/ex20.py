import numpy as np

def simulate_dice(n_rolls):
    rolls = np.random.randint(1, 7, size=n_rolls)
    theoretical = 1 / 6

    print(f"=== Mô phỏng {n_rolls} lần tung xúc xắc ===")
    for face in range(1, 7):
        count = np.sum(rolls == face)
        prob = count / n_rolls
        print(f"Mặt {face}: {count} lần | Thực nghiệm: {prob:.4f} | Lý thuyết: {theoretical:.4f}")
    print()
np.random.seed(42)
simulate_dice(10_000)
simulate_dice(100_000)
