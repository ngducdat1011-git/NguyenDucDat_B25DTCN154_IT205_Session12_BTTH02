saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("Danh sách sổ tiết kiệm:")

                for i, account in enumerate(saving_accounts, 1):
                    print(f"{i}. Mã sổ: {account['account_id']} | Khách hàng: {account['customer_name']} | Số tiền gửi: {account['balance']} | Kỳ hạn: {account['term_months']} tháng | Lãi suất: {account['interest_rate']}%/năm | Trạng thái: {account['status']}")

        case "2":
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            customer_name = input("Nhập tên khách hàng: ").strip()
            balance = input("Nhập số tiền gửi: ")
            term_months = input("Nhập kỳ hạn gửi theo tháng: ")
            interest_rate = input("Nhập lãi suất năm: ")

            is_exist = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    is_exist = True
                    break

            if is_exist:
                print("Mã sổ tiết kiệm đã tồn tại!")

            elif customer_name == "":
                print("Tên khách hàng không được để trống")

            elif (not balance.isdigit() or int(balance) <= 0 or not term_months.isdigit() or int(term_months) <= 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

            elif not interest_rate.replace(".", "", 1).isdigit() or float(interest_rate) <= 0:
                print("Lãi suất không hợp lệ!")

            else:
                new_account = {
                    "account_id": account_id,
                    "customer_name": customer_name,
                    "balance": int(balance),
                    "term_months": int(term_months),
                    "interest_rate": float(interest_rate),
                    "status": "active"
                }

                saving_accounts.append(new_account)
                print("Mở sổ tiết kiệm thành công!")

        case "3":
            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

            found = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True

                    if account["status"] == "closed":
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    else:
                        customer_name = input("Nhập tên khách hàng mới: ").strip()
                        balance = input("Nhập số tiền gửi mới: ")
                        term_months = input("Nhập kỳ hạn mới theo tháng: ")
                        interest_rate = input("Nhập lãi suất năm mới: ")

                        if customer_name == "":
                            print("Tên khách hàng không được để trống")

                        elif (not balance.isdigit() or int(balance) <= 0 or
                              not term_months.isdigit() or int(term_months) <= 0):
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                        elif not interest_rate.replace(".", "", 1).isdigit() or float(interest_rate) <= 0:
                            print("Lãi suất không hợp lệ!")

                        else:
                            account["customer_name"] = customer_name
                            account["balance"] = int(balance)
                            account["term_months"] = int(term_months)
                            account["interest_rate"] = float(interest_rate)

                            print("Cập nhật thành công!")
                    break

            if not found:
                print("Không tìm thấy mã sổ tiết kiệm!")

        case "4":
            account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

            found = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True

                    account["status"] = "closed"

                    print("Tất toán sổ tiết kiệm thành công!")
                    break

            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "5":
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

            found = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True

                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        interest = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
                        total_money = account["balance"] + interest

                        print(f"Tiền lãi dự kiến: {interest}")
                        print(f"Tổng tiền nhận khi đến hạn: {total_money}")

                    break

            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "6":
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            actual_months = input("Nhập số tháng thực gửi: ")

            found = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True

                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")

                    elif not actual_months.isdigit() or int(actual_months) <= 0:
                        print("Số tháng thực gửi không hợp lệ!")

                    else:
                        actual_months = int(actual_months)

                        if actual_months < account["term_months"]:
                            applied_rate = 0.5
                            print("Khách hàng rút trước hạn")
                        else:
                            applied_rate = account["interest_rate"]
                            print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                        interest = account["balance"] * applied_rate / 100 * actual_months / 12
                        total_money = account["balance"] + interest

                        print(f"Tiền lãi thực nhận: {interest}")
                        print(f"Tổng tiền thực nhận: {total_money}")

                    break

            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "7":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")