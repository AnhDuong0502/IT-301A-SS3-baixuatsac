import random
import timeit

N = 200_000
REPEATS = 5


def build_datasets(n):
    rng = random.Random(42)
    random_data = [rng.randint(0, 1_000_000) for _ in range(n)]
    sorted_data = list(range(n))
    reversed_data = list(range(n, 0, -1))

    nearly_sorted_data = list(range(n))
    swap_pairs = (n // 100) // 2
    for _ in range(swap_pairs):
        i = rng.randrange(n)
        j = rng.randrange(n)
        nearly_sorted_data[i], nearly_sorted_data[j] = (
            nearly_sorted_data[j],
            nearly_sorted_data[i],
        )

    return [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp", sorted_data),
        ("Xếp ngược", reversed_data),
        ("Đã xếp, đảo 1%", nearly_sorted_data),
    ]


def measure_timsort():
    print(f"=== ĐO THỜI GIAN sorted() TRÊN {N:,} PHẦN TỬ ===")
    print(f"{'Loại dữ liệu':<20} | {'Thời gian trung bình (ms)':>25}")
    print("-" * 50)
    for label, data in build_datasets(N):
        elapsed_sec = timeit.timeit(lambda d=data: sorted(d), number=REPEATS)
        avg_ms = (elapsed_sec / REPEATS) * 1000.0
        print(f"{label:<20} | {avg_ms:>25.2f}")


def demonstrate_stability():
    print("\n=== MINH HỌA TÍNH ỔN ĐỊNH (STABILITY) CỦA TIMSORT ===")
    registrations = [
        ["ShadowFox", 2350, "Đăng ký thứ 1"],
        ["Bông", 1980, "Đăng ký thứ 2"],
        ["KiraVN", 2350, "Đăng ký thứ 3"],
        ["Tí Nị", 2100, "Đăng ký thứ 4"],
        ["Zed99", 1980, "Đăng ký thứ 5"],
        ["Hải Đăng", 2350, "Đăng ký thứ 6"],
    ]
    ranked = sorted(registrations, key=lambda item: item[1], reverse=True)
    for rank, item in enumerate(ranked, start=1):
        print(f"Hạng {rank}: {item[0]:<10} | {item[1]} điểm | ({item[2]})")


if __name__ == "__main__":
    measure_timsort()
    demonstrate_stability()
