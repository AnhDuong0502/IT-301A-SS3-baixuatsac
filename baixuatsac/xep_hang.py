"""Nghiệp vụ bảng xếp hạng mùa giải của giải đấu Liên Quân Mobile do Garena tổ chức.

Mỗi người chơi là một list: [tên trong game, điểm xếp hạng]. Tên không trùng nhau (không phân biệt hoa thường).
Bảng xếp hạng: điểm cao trước; bằng điểm thì ai đứng trước trong danh sách đăng ký xếp trước.
"""
import timeit

SAMPLE_PLAYERS = [
    ["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350],
    ["MèoMun", 1520], ["Tí Nị", 2100], ["Zed99", 1980],
]


def make_players():
    """Có sẵn. Trả về bản sao danh sách đăng ký mẫu."""
    return [p[:] for p in SAMPLE_PLAYERS]


def make_big_players(n):
    """Có sẵn. Danh sách giả lập n người chơi, nhiều người bằng điểm."""
    return [[f"P{k:06d}", 1000 + (k * 7919) % 1500] for k in range(n)]


def top_slow(players, k):
    """Có sẵn. Bản cũ, KHÔNG sửa. List k người đứng đầu bảng xếp hạng (ít hơn k thì trả tất cả); không làm đổi players."""
    pool = players[:]
    result = []
    while pool and len(result) < k:
        best = 0
        for i in range(1, len(pool)):
            if pool[i][1] > pool[best][1]:
                best = i
        result.append(pool.pop(best))
    return result


def rank_slow(players, name):
    """Có sẵn. Bản cũ, KHÔNG sửa. Hạng (đếm từ 1) của người chơi có tên name hoặc None."""
    ranked = top_slow(players, len(players))
    for i, p in enumerate(ranked):
        if p[0].lower() == name.strip().lower():
            return i + 1
    return None


def top_fast(players, k):
    pool = sorted(players, key=lambda player: player[1], reverse=True)
    return pool[:k]


def rank_fast(players, name):
    target = name.strip().lower()
    target_idx = -1
    target_score = 0
    for i, p in enumerate(players):
        if p[0].lower() == target:
            target_idx = i
            target_score = p[1]
            break
    if target_idx == -1:
        return None

    ahead = 0
    for i, p in enumerate(players):
        if p[1] > target_score or (p[1] == target_score and i < target_idx):
            ahead += 1
    return ahead + 1


def find_player(players, name):
    for p in players:
        if p[0].strip().lower() == name.strip().lower():
            return p
    return None


def apply_match(players, name, delta_text):
    player = next(
        (p for p in players if p[0].strip().lower() == name.strip().lower()),
        None
    )

    if player is None:
        raise ValueError(f"Không có người chơi {name.strip()}")

    try:
        delta = int(delta_text)
    except ValueError:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    if not -100 <= delta <= 100:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    player[1] = max(0, player[1] + delta)

    return player


def benchmark(sizes, number=1):
    rows = []
    for n in sizes:
        players = make_big_players(n)
        last_name = players[-1][0]
        slow_ms = (timeit.timeit(lambda: rank_slow(players, last_name), number=number) / number) * 1000
        fast_ms = (timeit.timeit(lambda: rank_fast(players, last_name), number=number) / number) * 1000
        rows.append((n, slow_ms, fast_ms))
    return rows
