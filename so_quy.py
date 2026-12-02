"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000          # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Số dư cuối = OPENING + tổng THU - tổng CHI."""
    total = OPENING
    for tx in book:
        if tx[1] == "THU":
            total += tx[2]
        else:
            total -= tx[2]

    return total

def running_balances(book):
    """List số dư ngay sau từng giao dịch, theo thứ tự sổ. Phải làm trong một lượt duyệt (O(n)),
    không tính lại từ đầu cho mỗi dòng."""
    result = []
    total = OPENING
    for tx in book:
        if tx[1] == "THU":
            total += tx[2]
        else:
            total -= tx[2]
        result.append(total)

    return result

def next_code(book):
    """Mã giao dịch tiếp theo: "GD" + số thứ tự (ít nhất 3 chữ số), số thứ tự = số giao dịch hiện có + 1."""
    number = len(book) + 1
    return f"GD{number:03d}"

def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    kind = kind_text.strip().upper()

    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")
    amount_text = amount_text.strip()
    if not amount_text.isdigit() or int(amount_text) == 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(amount_text)
    current = balance(book)

    if kind == "CHI" and amount > current:
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current)}")

    tx = [next_code(book), kind, amount]
    book.append(tx)

    return tx

def totals(book):
    """(tổng THU, tổng CHI, số dư cuối)."""
    total_income = 0
    total_expense = 0

    for tx in book:
        if tx[1] == "THU":
            total_income += tx[2]
        else:
            total_expense += tx[2]

    current = OPENING + total_income - total_expense

    return total_income, total_expense, current

def top_expenses(book, k):
    """k khoản CHI lớn nhất, lớn trước; bằng nhau giữ thứ tự trong sổ; không làm đổi book."""
    expenses = []
    for tx in book:
        if tx[1] == "CHI":
            expenses.append(tx)
    ranked = sorted(expenses, key=lambda tx: tx[2], reverse=True)

    return ranked[:k]

def benchmark(sizes, number=10):
    """Với từng n trong sizes, trên make_big_book(n): đo bằng timeit thời gian một lần balance (ms)
    và lấy sys.getsizeof của list sổ (byte). Trả về list bộ (n, ms, byte)."""
    result = []
    for n in sizes:
        book = make_big_book(n)
        elapsed = timeit.timeit(
            lambda: balance(book),
            number=number
        )

        ms = elapsed / number * 1000
        size = sys.getsizeof(book)
        result.append((n, ms, size))

    return result