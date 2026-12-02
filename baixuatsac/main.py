from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    raw_k = input("Số người: ").strip()
    try:
        k = int(raw_k)
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    if k <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    for idx, p in enumerate(top_fast(players, k), start=1):
        print(f"{idx}. {p[0]} - {p[1]} điểm")


def match_menu(players):
    name = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")
    try:
        player = apply_match(players, name, delta_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    rank = rank_fast(players, player[0])
    print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")


def benchmark_menu():
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")
    prev_slow = None
    prev_fast = None
    for n, slow_ms, fast_ms in rows:
        if prev_slow is None:
            print(f"{n} | {slow_ms:.1f} | {fast_ms:.2f}")
        else:
            r_slow = slow_ms / prev_slow if prev_slow > 0 else 0
            r_fast = fast_ms / prev_fast if prev_fast > 0 else 0
            print(f"{n} | {slow_ms:.1f} (x{r_slow:.1f}) | {fast_ms:.2f} (x{r_fast:.1f})")
        prev_slow = slow_ms
        prev_fast = fast_ms


def main():
    players = make_players()
    while True:
        show_menu()
        choose = input("Chọn chức năng (1-5): ").strip()
        match choose:
            case "1":
                top_menu(players)
            case "2":
                match_menu(players)
            case "3":
                name = input("Tên người chơi: ")
                player = find_player(players, name)
                if player is None:
                    print(f"Không có người chơi {name.strip()}")
                else:
                    rank = rank_fast(players, player[0])
                    print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")
            case "4":
                benchmark_menu()
            case "5":
                print("Đã khóa bảng xếp hạng. GG!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
