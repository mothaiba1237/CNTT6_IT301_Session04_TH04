from tien_dien import (
    TIERS, make_customers, money, usage,
    bill, breakdown, total_bill, top_user, update_reading
)


def show_menu():
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def view_menu(customers):
    """Menu xem tiền điện."""

    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        for customer in customers:
            kwh = usage(customer)
            amount = bill(kwh, TIERS)

            print(
                f"{customer[0]} | {customer[1]} | "
                f"{kwh} kWh | {money(amount)}"
            )

    elif choice == "2":
        code = input("Mã khách hàng: ").strip().upper()

        customer = find_customer(customers, code)

        if customer is None:
            print(f"Lỗi: Không có khách hàng {code}")
            return

        kwh = usage(customer)

        if kwh == 0:
            print("Tháng này không dùng điện.")
            return

        details = breakdown(kwh, TIERS)

        for level, used, amount in details:
            print(f"Bậc {level}: {used} kWh = {money(amount)}")

    else:
        print("Lựa chọn không hợp lệ.")


def find_customer(customers, code, index=0):
    """Tìm khách hàng theo mã."""

    if index >= len(customers):
        return None

    if customers[index][0].upper() == code:
        return customers[index]

    return find_customer(customers, code, index + 1)


def main():
    customers = make_customers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(customers)

        elif choice == "2":
            code = input("Mã khách hàng: ")
            reading = input("Chỉ số mới: ")

            try:
                customer = update_reading(
                    customers, code, reading
                )

                kwh = usage(customer)
                amount = bill(kwh, TIERS)

                print(
                    f"Đã ghi {customer[0]}: "
                    f"{kwh} kWh, {money(amount)}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            amount = total_bill(customers, TIERS)
            print(f"Tổng tiền điện cả tổ: {money(amount)}")

        elif choice == "4":
            customer = top_user(customers)

            if customer is not None:
                print(
                    f"Dùng nhiều nhất: {customer[0]} - "
                    f"{customer[1]} ({usage(customer)} kWh)"
                )

        elif choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
