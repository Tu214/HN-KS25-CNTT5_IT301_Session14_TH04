# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

Quy ước: dữ liệu gõ vào là `str`. Mã vé được `strip()` và `upper()` nên `lt1001` và `LT1001` là một vé. Lỗi dữ liệu được bắt trong `main` và in ra dạng `Lỗi: <thông báo>`, chương trình không dừng và dữ liệu không đổi.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Quét vé | mã vé (str) | `Mời vào, ghế F07.` (vé được thêm vào `scanned`) | Bẫy 1, quét lần hai: `Lỗi: Vé LT1001 đã quét, ghế F07`, số khách đã vào không đổi. Bẫy 2, vé suất khác hoặc vé đã hoàn: `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| 2. Hoàn vé | mã vé (str) | `Đã hoàn vé, ghế H10 được mở bán lại.` (vé bị xóa khỏi suất chiếu) | Bẫy 3, vé đã quét: `Lỗi: Vé đã quét, không hoàn được`, vé vẫn tính là đã vào. Bẫy 2, vé không có (kể cả vé vừa hoàn): `Lỗi: Vé không thuộc suất chiếu này: <MÃ>` |
| 3. Thống kê, chọn `1` | cách thống kê (str) | `Đã vào 2/7 khách` | Bẫy 4: sau khi hoàn vé, tổng số vé (mẫu số) giảm |
| 3. Thống kê, chọn `2` | cách thống kê (str) | `Chưa vào: LT1002 (F08), LT1004 (G02), ...` theo thứ tự bán | Bẫy 4: tất cả đã vào thì in `Chưa vào: không có`. Chọn khác `1`, `2`: `Lựa chọn không hợp lệ.` |
| 4. Thoát | không có | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` | Menu chính nhập khác 1 đến 4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```plaintext
main():
    tickets = make_show()            # dict: mã vé -> ghế, theo thứ tự bán
    scanned = set()                  # các mã vé đã quét
    lặp mãi:
        in menu; đọc choice
        thử:
            "1": seat = scan(tickets, scanned, đọc mã); in "Mời vào, ghế <seat>."
            "2": seat = refund(tickets, scanned, đọc mã); in "Đã hoàn vé, ghế <seat> được mở bán lại."
            "3": đọc cách thống kê
                 "1" -> in arrived_line(...)
                 "2" -> in "Chưa vào: " + các phần tử của not_arrived(...) nối bằng ", " (hoặc "không có")
                 khác -> in "Lựa chọn không hợp lệ."
            "4": in arrived_line(...) + ". Đóng cửa phòng chiếu!", thoát vòng lặp
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
        bắt ValueError: in "Lỗi: <thông báo>"        # chương trình không dừng
        bắt EOFError: thoát vòng lặp

scan(tickets, scanned, text):
    code = text.strip().upper()
    nếu code không có trong tickets: báo "Vé không thuộc suất chiếu này: <code>"
    nếu code có trong scanned: báo "Vé <code> đã quét, ghế <ghế>"
    scanned.add(code); trả về tickets[code]

refund(tickets, scanned, text):
    code = chuẩn hoá
    nếu code không có trong tickets: báo "Vé không thuộc suất chiếu này: <code>"
    nếu code có trong scanned: báo "Vé đã quét, không hoàn được"
    trả về tickets.pop(code)                       # xóa vé, trả ghế

arrived_line: "Đã vào <len(scanned)>/<len(tickets)> khách"
not_arrived:  duyệt tickets theo thứ tự thêm vào, giữ "mã (ghế)" của vé chưa có trong scanned
```

Các hàm nghiệp vụ không gọi `input()`, `print()`. Kiểm tra "không thuộc suất chiếu" đặt trước kiểm tra "đã quét", nên vé lạ luôn báo lỗi không thuộc suất chiếu.

## 3. Sau từng thao tác

Theo màn hình mẫu và các lượt sau trong kịch bản của `kiem_tra.py`. `Số vé của suất` là `len(tickets)`.

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---|---|
| Bắt đầu | {} | 8 | |
| 1. Quét `LT1001` | {LT1001} | 8 | `Mời vào, ghế F07.` |
| 1. Quét `lt1001` | {LT1001} (không đổi) | 8 | `Lỗi: Vé LT1001 đã quét, ghế F07` |
| 1. Quét `LT2001` | {LT1001} (không đổi) | 8 | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| 1. Quét `lt1003` | {LT1001, LT1003} | 8 | `Mời vào, ghế G01.` |
| 2. Hoàn `LT1005` | {LT1001, LT1003} | 7 | `Đã hoàn vé, ghế H10 được mở bán lại.` |
| 2. Hoàn `LT1003` | {LT1001, LT1003} (không đổi) | 7 | `Lỗi: Vé đã quét, không hoàn được` |
| 3. Thống kê `1` | {LT1001, LT1003} | 7 | `Đã vào 2/7 khách` |
| 3. Thống kê `2` | {LT1001, LT1003} | 7 | `Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)` |
| 3. Thống kê `9` | {LT1001, LT1003} | 7 | `Lựa chọn không hợp lệ.` |
| 1. Quét `LT1005` (đã hoàn) | {LT1001, LT1003} (không đổi) | 7 | `Lỗi: Vé không thuộc suất chiếu này: LT1005` |
| Menu chọn `8` | {LT1001, LT1003} | 7 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| 4. Thoát | {LT1001, LT1003} | 7 | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` |

## 4. Dict, set và Big-O

**Vì sao vé của suất chiếu là dict.** Mỗi mã vé gắn với một ghế (cặp khóa -> giá trị), và nghiệp vụ cần tra ghế theo mã vé ngay lúc quét (`tickets[code]`) nên dict tra trong O(1) trung bình. Dict còn giữ **thứ tự thêm vào** (thứ tự bán) nên `not_arrived` duyệt `tickets.items()` là ra đúng thứ tự bán, và xóa một vé bằng `pop` thì các vé còn lại vẫn giữ thứ tự.

**Vì sao vé đã quét là set.** Với vé đã quét chỉ cần biết "mã này đã có chưa" và thêm vào; không cần giá trị đi kèm, không cần thứ tự, và không bao giờ có mã trùng (set tự loại trùng). Set cho `in` và `add` O(1) trung bình. Ghế của vé đã quét không cần lưu thêm vì đã có trong `tickets`.

**So với list.** Kiểm tra `code in scanned_list` phải so từng phần tử, O(m) với m là số vé đã quét, nên quét k vé tốn khoảng O(k²) tổng. Ở môi trường soạn bài, thêm 10.000 mã vào list có kiểm tra `in` trước mỗi lần tốn khoảng 321 ms, còn với set chỉ khoảng 0,9 ms; chênh lệch tăng nhanh theo số vé nên suất 100.000 vé sẽ nghẽn ở cổng.

| Hàm | Big-O | Lý do |
|---|---|---|
| `scan` | O(1) trung bình | `code in tickets`, `code in scanned`, `scanned.add`, `tickets[code]` đều là tra bảng băm, không duyệt danh sách vé |
| `refund` | O(1) trung bình | Hai lần tra khóa và `tickets.pop(code)` (xóa khóa khỏi dict) đều O(1) |
| `arrived_line` | O(1) | `len` của set và dict lấy ngay |
| `not_arrived` | O(n) | Phải duyệt hết n vé của suất để lọc vé chưa quét (mỗi lần `code not in scanned` là O(1)) |

Suất chiếu 100.000 vé, quét 50.000 vé: 50.000 × O(1) xong trong chưa đến 1 giây (mục kiểm tra của `kiem_tra.py` yêu cầu dưới 2 giây). Tổng bộ nhớ là O(n + m): dict n vé và set m mã đã quét.