TIERS = [
    (50, 1893),
    (50, 1956),
    (100, 2271),
    (100, 2860),
    (100, 3197),
    (None, 3302)
]

SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tính tiền điện bằng đệ quy."""

    if kwh <= 0 or len(tiers) == 0:
        return 0

    limit, price = tiers[0]

    if limit is None:
        return kwh * price

    used = min(kwh, limit)
    remaining = kwh - used

    return used * price + bill(remaining, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """Trả về chi tiết tiền điện từng bậc."""

    if kwh <= 0 or len(tiers) == 0:
        return []

    limit, price = tiers[0]

    if limit is None:
        return [(level, kwh, kwh * price)]

    used = min(kwh, limit)
    remaining = kwh - used

    if used == 0:
        return []

    return (
        [(level, used, used * price)]
        + breakdown(remaining, tiers[1:], level + 1)
    )


def total_bill(customers, tiers):
    """Tính tổng tiền điện của tất cả hộ."""

    if len(customers) == 0:
        return 0

    customer = customers[0]

    return bill(usage(customer), tiers) + total_bill(
        customers[1:], tiers
    )


def top_user(customers):
    """Tìm hộ dùng nhiều điện nhất."""

    if len(customers) == 0:
        return None

    if len(customers) == 1:
        return customers[0]

    first = customers[0]
    best_rest = top_user(customers[1:])

    if usage(first) >= usage(best_rest):
        return first

    return best_rest


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho khách hàng."""

    code = code.strip().upper()
    reading_text = reading_text.strip()

    # Kiểm tra chỉ số
    if not reading_text.isdigit():
        raise ValueError("Chỉ số phải là số nguyên không âm")

    new_reading = int(reading_text)

    def find_customer(index):
        if index >= len(customers):
            raise ValueError(f"Không có khách hàng {code}")

        customer = customers[index]

        if customer[0].upper() == code:
            return customer

        return find_customer(index + 1)

    customer = find_customer(0)

    # Kiểm tra chỉ số mới
    if new_reading < customer[2]:
        raise ValueError(
            f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({customer[2]})"
        )

    # Chỉ cập nhật khi dữ liệu hợp lệ
    customer[3] = new_reading

    return customer
