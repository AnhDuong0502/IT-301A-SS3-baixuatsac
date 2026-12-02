# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem top k** (`top_menu`, `top_fast`) | `k`: chuỗi nhập từ bàn phím, chuyển sang số nguyên dương `int` (`k >= 1`). | Danh sách tối đa `k` người đứng đầu theo định dạng `<hạng>. <tên> - <điểm> điểm` (điểm cao xếp trước; bằng điểm ai đăng ký trước xếp trước). | - `k > len(players)`: in toàn bộ người chơi hiện có, không báo lỗi.<br>- Danh sách rỗng: không in dòng nào (`[]`).<br>- `k <= 0` hoặc không phải số nguyên (`"0"`, `"-3"`, `"abc"`): in `Lỗi: Số người phải là số nguyên dương`. |
| **2. Cập nhật điểm sau trận** (`match_menu`, `apply_match`) | `name` (`str`): tên người chơi (không phân biệt hoa thường, có thể dư khoảng trắng hai đầu).<br>`delta_text` (`str`): điểm cộng/trừ từ `-100` đến `100`. | Cộng/trừ điểm trực tiếp cho người chơi và in `<tên gốc> có <điểm mới> điểm, hạng <h>/<n>.` | - Trừ quá số điểm hiện có (`40` trừ `-100`): điểm hạ về `0` (không âm).<br>- Tên không tồn tại (`" Faker "`): giữ nguyên bảng, in `Lỗi: Không có người chơi Faker`.<br>- Điểm ngoài `-100..100` hoặc không phải số nguyên (`"-2000"`, `"1.5"`): giữ nguyên bảng, in `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100`. |
| **3. Tra cứu hạng** (`find_player`, `rank_fast`) | `name` (`str`): tên người chơi cần tra cứu (không phân biệt hoa thường). | In `Hạng của <tên gốc>: <h>/<n> (<điểm> điểm).` | - Bằng điểm: người đăng ký trước có hạng nhỏ hơn (cao hơn).<br>- Tên không tồn tại (`"Không Tên"`): in `Không có người chơi Không Tên`. |
| **4. Đo so sánh bản cũ và bản mới** (`benchmark_menu`, `benchmark`) | Không nhập từ bàn phím; dùng `SIZES = (500, 1000, 2000)` trên `make_big_players(n)`. | Bảng 3 cột `n \| bản cũ (ms) \| bản mới (ms)` kèm hệ số gấp lên `(x...)` giữa các mốc `n`. | Không làm thay đổi danh sách người chơi đang quản lý ở menu chính. |
| **5. Thoát / Nhập sai menu** (`main`) | `choose` (`str`): lựa chọn từ `"1"` đến `"5"`. | Nhập `"5"`: in `Đã khóa bảng xếp hạng. GG!` và kết thúc vòng lặp. | Nhập ngoài `"1".."5"` (`"9"`, `"abc"`, rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiển thị lại menu. |

### Luồng chương trình chính (`main.py`)

```text
BẮT ĐẦU:
    players <- make_players()
    LẶP VÔ HẠN:
        In menu chính (1..5)
        Đọc lựa chọn choose và cắt khoảng trắng hai đầu
        NẾU choose == "1":
            Đọc k -> kiểm tra số nguyên dương -> gọi top_fast(players, k) -> in từng dòng xếp hạng
        NẾU choose == "2":
            Đọc name và delta_text
            THỬ gọi apply_match(players, name, delta_text) rồi gọi rank_fast(players, tên) -> in điểm & hạng mới
            BẮT ValueError -> in "Lỗi: <nội dung lỗi>"
        NẾU choose == "3":
            Đọc name -> gọi find_player(players, name)
            Nếu None -> in "Không có người chơi <name>"
            Ngược lại -> gọi rank_fast(players, tên) -> in hạng và điểm
        NẾU choose == "4":
            Gọi benchmark((500, 1000, 2000)) -> in bảng thời gian và tỷ lệ tăng
        NẾU choose == "5":
            In "Đã khóa bảng xếp hạng. GG!" -> THOÁT VÒNG LẶP
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
```

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow(players, k)` | Sao chép `players` sang `pool` (`n` phần tử). Lặp `m = min(k, n)` lần: mỗi lần quét toàn bộ phần còn lại của `pool` để tìm vị trí điểm lớn nhất `best`, rồi gọi `pool.pop(best)` (phải dồn các phần tử phía sau `best`). | Khi lấy cả bảng (`k = n`): số phép so sánh là `(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2`, cộng chi phí dồn mảng khi `pop` tối đa `~ n^2 / 2` bước. Tổng quát với `k`: xấp xỉ `k*n` đến `n^2` bước. | Thời gian: `O(n^2)` (khi `k = n`, hoặc `O(n * k)` phép so sánh + chi phí `pop` `O(n)` mỗi vòng).<br>Bộ nhớ phụ: `O(n)`. |
| `rank_slow(players, name)` | Gọi `top_slow(players, len(players))` để sắp xếp chọn lại toàn bộ `n` người chơi từ đầu đến cuối, sau đó duyệt tuyến tính mảng `ranked` để tìm vị trí người có tên `name`. | Khoảng `n(n - 1) / 2` phép so sánh trong `top_slow` + chi phí `pop` + tối đa `n` bước tìm tên. | Thời gian: `O(n^2)`.<br>Bộ nhớ phụ: `O(n)`. |

**Vì sao tra hạng một người trong `rank_slow` lại tốn ngang dựng cả bảng:**
Để biết thứ hạng của chỉ **một** người chơi, `rank_slow` lại gọi `top_slow(players, len(players))` — tức là dựng mới hoàn toàn bảng xếp hạng của cả `n` người rồi mới dò tìm tên. Khi giải đấu có hàng trăm nghìn người chơi và nhiều người mở ứng dụng cùng lúc sau trận, mỗi lượt tra hạng đều thực hiện hàng chục tỷ thao tác (`O(n^2)`), làm máy chủ bị quá tải.

## 3. Thiết kế bản mới; bằng điểm

1. **Thiết kế `top_fast(players, k)`:**
   - Sử dụng `sorted(players, key=lambda player: player[1], reverse=True)[:k]`.
   - Hàm `sorted()` tạo một danh sách mới chứa tham chiếu tới các phần tử đã sắp theo điểm giảm dần rồi cắt `k` phần tử đầu, hoàn toàn không làm thay đổi thứ tự của danh sách đăng ký `players`.
   - **Vì sao bằng điểm vẫn đúng thứ tự:** Hàm `sorted()` của Python cài đặt thuật toán **Timsort**, là thuật toán sắp xếp **ổn định (stable)**. Ngay cả khi bật `reverse=True`, Python vẫn đảm bảo hai người chơi có cùng `player[1]` (bằng điểm) sẽ giữ nguyên thứ tự xuất hiện ban đầu trong `players` — ai đăng ký trước (chỉ số nhỏ hơn) sẽ luôn xếp trước.

2. **Thiết kế `rank_fast(players, name)` (không sắp xếp, không gọi bản cũ):**
   - **Bước 1:** Chuẩn hóa `target = name.strip().lower()`, duyệt `players` để tìm chỉ số đăng ký `target_idx` và điểm số `target_score` của người chơi. Nếu không tìm thấy thì trả về `None`.
   - **Bước 2:** Duyệt qua danh sách `players` đúng một lượt để đếm số người `ahead` chắc chắn xếp trên người cần tìm. Theo quy tắc bảng xếp hạng, người chơi ở vị trí `i` xếp trên `target_idx` khi và chỉ khi:
     - `players[i][1] > target_score` (có điểm cao hơn hẳn), **hoặc**
     - `players[i][1] == target_score` và `i < target_idx` (bằng điểm nhưng đăng ký trước).
   - **Bước 3:** Trả về hạng là `ahead + 1`.
   - Cách này xử lý chính xác tuyệt đối trường hợp bằng điểm mà không cần sắp xếp hay cấp phát mảng phụ.

## 4. Big-O và số đo

### So sánh độ phức tạp hai bản

| Hàm | Bản cũ (Thời gian / Bộ nhớ phụ) | Bản mới (Thời gian / Bộ nhớ phụ) |
|---|---|---|
| Xem top `k` (`top_slow` vs `top_fast`) | Thời gian: `O(n^2)` (trường hợp xấu / `k ≈ n`)<br>Bộ nhớ phụ: `O(n)` | Thời gian: `O(n log n)`<br>Bộ nhớ phụ: `O(n)` |
| Tra cứu hạng (`rank_slow` vs `rank_fast`) | Thời gian: `O(n^2)`<br>Bộ nhớ phụ: `O(n)` | Thời gian: `O(n)`<br>Bộ nhớ phụ: `O(1)` |

### Số đo thực nghiệm (Chức năng 4)

Phiên bản Python, máy đo: Python 3.12.14 (64-bit) trên Windows 10/11 x64.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 5.2 | 0.05 |
| 1.000 | 20.6 (x4.0) | 0.10 (x2.0) |
| 2.000 | 82.9 (x4.0) | 0.20 (x2.0) |

*(Nhận xét: Khi `n` tăng gấp đôi từ `500 -> 1.000 -> 2.000`, thời gian của `rank_slow` tăng xấp xỉ **4 lần** đúng đặc trưng hàm bậc hai `O(n^2)`, trong khi `rank_fast` chỉ tăng xấp xỉ **2 lần** đúng đặc trưng hàm tuyến tính `O(n)`).*

## Nghiên cứu mở rộng

Kết quả chạy `python nghien_cuu.py` trên danh sách `200.000` số nguyên (trung bình 5 lần đo trên Python 3.12):

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | ~46.50 ms |
| Đã xếp | ~2.10 ms |
| Xếp ngược | ~2.45 ms |
| Đã xếp, đảo 1% | ~14.80 ms |

### Tính ổn định và Timsort

1. **Tính ổn định (Stability) là gì và vì sao `top_fast` cần nó:**
   - Một thuật toán sắp xếp được gọi là **ổn định** nếu với mọi cặp phần tử có khóa so sánh bằng nhau (`key(A) == key(B)`), phần tử nào đứng trước trong danh sách đầu vào thì sau khi sắp xếp vẫn đứng trước.
   - Trong bài toán bảng xếp hạng Liên Quân, quy tắc yêu cầu: *"điểm cao trước; bằng điểm thì ai đăng ký trước xếp trước"*. Vì danh sách `players` đã lưu sẵn theo thứ tự đăng ký, nhờ Timsort ổn định nên `top_fast` chỉ cần sắp theo khóa duy nhất là điểm số (`key=lambda player: player[1], reverse=True`) mà những người bằng điểm như `ShadowFox` (2350, đăng ký trước) vẫn tự động đứng trên `KiraVN` (2350, đăng ký sau). Nếu dùng một thuật toán không ổn định (như Quicksort hoặc Heapsort thông thường), thứ tự đăng ký của những người bằng điểm có thể bị tráo đổi sai quy định.

2. **Vì sao Timsort chạy rất nhanh trên dữ liệu đã xếp, xếp ngược và gần như đã xếp:**
   - **Timsort** (do Tim Peters thiết kế cho Python từ năm 2002, lai giữa *Merge Sort* và *Binary Insertion Sort*) không chia đôi mảng một cách mù quáng mà tận dụng trật tự có sẵn trong dữ liệu thực tế bằng cách quét tìm các đoạn con đơn điệu tự nhiên gọi là **natural runs** (dãy tăng dần `a[0] <= a[1] <= ...` hoặc giảm dần ngặt `a[0] > a[1] > ...`).
   - Với **dãy đã xếp**: Timsort quét một mạch từ đầu đến cuối thấy cả mảng `200.000` số là một `run` tăng dần duy nhất, không phải trộn lần nào nên đạt độ phức tạp tốt nhất **`O(n)`** (chỉ tốn vài mili-giây).
   - Với **dãy xếp ngược**: Timsort nhận diện cả mảng là một `run` giảm dần ngặt rồi chỉ cần đảo ngược tại chỗ (in-place reverse) trong **`O(n)`**, cũng nhanh tương đương dãy đã xếp.
   - Với **dãy gần như đã xếp (đảo 1% vị trí)**: Phần lớn mảng vẫn tạo thành các đoạn tăng dần dài; các đoạn ngắn được mở rộng lên kích thước tối thiểu (`minrun`, từ 32 đến 64 phần tử) bằng *Binary Insertion Sort* rồi trộn thông minh kèm chế độ **galloping** (nhảy bước lũy thừa để bỏ qua nhanh cả khối phần tử của run này nhỏ hơn run kia), nên số phép so sánh ít hơn rất nhiều so với mảng ngẫu nhiên hoàn toàn (`O(n log n)`).

### Nguồn đã đọc

1. Python Software Foundation, *Sorting Techniques (Sorting HOWTO) — Sort Stability and Complex Sorts*, tài liệu chính thức của Python: https://docs.python.org/3/howto/sorting.html
2. Tim Peters (2002), *CPython `Objects/listsort.txt` — Mô tả thiết kế thuật toán Timsort trong mã nguồn CPython*: https://github.com/python/cpython/blob/main/Objects/listsort.txt
3. Hỗ trợ tổng hợp khái niệm Timsort & galloping mode theo quy định mức **AI-1** (đã tự viết script `nghien_cuu.py` đo kiểm chứng thực nghiệm trên 4 tập dữ liệu 200.000 phần tử và kiểm tra tính ổn định trên ví dụ người chơi bằng điểm).
