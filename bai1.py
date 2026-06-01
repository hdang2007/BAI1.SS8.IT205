account_name = ""
video_title = ""
video_description = ""
hashtag_input = ""

while True:

    print("\n+==================================+")
    print("| HỆ THỐNG QUẢN LÍ NỘI DUNG TIKTOK |")
    print("+==================================+")
    print("| 1. Nhập dữ liệu và xem báo cáo   |")
    print("| 2. Chuẩn hóa tên tài khoản       |")
    print("| 3. Kiểm tra hashtag             |")
    print("| 4. Tìm kiếm và thay thế từ khóa |")
    print("| 5. Thoát                        |")
    print("+==================================+")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    # Chức năng 1
    if choice == 1:

        account_name = input("Tên tài khoản: ")

        if not account_name.strip():
            print("Tên tài khoản không được rỗng")
            continue

        video_title = input("Tiêu đề video: ")

        video_description = input("Mô tả video: ")

        if not video_description.strip():
            print("Mô tả video không được rỗng")
            continue

        hashtag_input = input(
            "Nhập hashtag (cách nhau bởi dấu phẩy): "
        )

        description = video_description.strip()

        print("\n===== BÁO CÁO =====")

        print(
            "Tên tài khoản:",
            account_name.strip()
        )

        print(
            "Tiêu đề:",
            video_title.strip().title()
        )

        print(
            "Mô tả:",
            description
        )

        print(
            "Độ dài mô tả:",
            len(description)
        )

        print(
            "Số từ:",
            len(description.split())
        )

        print(
            "Danh sách hashtag:",
            hashtag_input
        )

        print(
            "Số lượng hashtag:",
            len(hashtag_input.split(","))
        )

        print(
            "Mô tả chữ thường:",
            description.lower()
        )

        print(
            "Mô tả chữ hoa:",
            description.upper()
        )

    # Chức năng 2
    elif choice == 2:

        if not account_name.strip():
            print("Chưa có tên tài khoản")
            continue

        print(
            "Tên tài khoản ban đầu:",
            account_name
        )

        print(
            "Tên tài khoản chuẩn hóa:",
            "@" + account_name.strip().lower()
        )

    # Chức năng 3
    elif choice == 3:

        tag = input("Nhập hashtag: ").strip()

        if tag == "":
            print("Hashtag không được rỗng")

        elif not tag.startswith("#"):
            print("Hashtag phải bắt đầu bằng #")

        elif len(tag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        elif " " in tag:
            print("Hashtag không được chứa khoảng trắng")

        else:
            print("Hashtag hợp lệ")

    # Chức năng 4
    elif choice == 4:

        if not video_description.strip():
            print("Chưa có mô tả video")
            continue

        keyword = input("Từ khóa cần tìm: ")
        replacement = input("Từ khóa thay thế: ")

        count = video_description.count(keyword)

        if count == 0:
            print("Không tìm thấy từ khóa")

        else:
            new_description = video_description.replace(
                keyword,
                replacement
            )

            print("Mô tả sau thay thế:")
            print(new_description)

            print(
                "Số lần xuất hiện:",
                count
            )

    # Chức năng 5
    elif choice == 5:
        print("Thoát chương trình")
        break