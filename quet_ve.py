"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    code = code_text.strip().upper()
    # Tra mã trong dict và set đều O(1) trung bình, không duyệt toàn bộ vé
    if code not in tickets:
        raise ValueError("Vé không thuộc suất chiếu này: %s" % code)
    if code in scanned:
        raise ValueError("Vé %s đã quét, ghế %s" % (code, tickets[code]))
    scanned.add(code)
    return tickets[code]


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    code = code_text.strip().upper()
    if code not in tickets:
        raise ValueError("Vé không thuộc suất chiếu này: %s" % code)
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")
    # Xóa vé khỏi suất chiếu (O(1)); các vé còn lại giữ nguyên thứ tự bán
    return tickets.pop(code)


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    return "Đã vào %d/%d khách" % (len(scanned), len(tickets))


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    # dict giữ thứ tự thêm vào nên duyệt tickets là duyệt theo thứ tự bán
    return ["%s (%s)" % (code, seat) for code, seat in tickets.items() if code not in scanned]