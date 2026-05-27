""" 
Input
    choice, sub_choice: lựa chọn menu (string → int)
    song_name: tên bài hát (string)
    position: vị trí chèn/xóa (string → int)

Output
    Hiển thị danh sách bài hát
    Thông báo thêm, xóa, sắp xếp thành công
    Báo lỗi nếu dữ liệu không hợp lệ

Giải pháp
    Dùng list để lưu bài hát
    Sử dụng:
        append() → thêm cuối danh sách
        insert() → chèn vào vị trí
        remove() / pop() → xóa bài hát
        sort() → sắp xếp A-Z
        enumerate() → đánh số thứ tự
        isdigit() → kiểm tra dữ liệu số
    Kiểm tra hợp lệ
        Menu phải nhập số
        Vị trí phải nằm trong phạm vi danh sách
        Không thao tác khi playlist rỗng

Thuật toán:
    Bắt đầu chương trình
    Khởi tạo playlist
    Lặp vô hạn:
        Hiển thị menu
        Nhập choice
        Nếu choice == 1:
            Thêm bài hát
        Nếu choice == 2:
            Hiển thị danh sách phát
        Nếu choice == 3:
            Xóa bài hát theo tên hoặc vị trí
        Nếu choice == 4:
            Sắp xếp hoặc hiển thị 3 bài đầu
        Nếu choice == 5:
            Thoát chương trình
 """

playlist = []

while True:
    print("""
========== MENU QUAN LY DANH SACH PHAT ==========
1. Them bai hat vao danh sach
2. Xem danh sach phat
3. Xoa bai hat khoi danh sach
4. Sap xep va trich xuat danh sach
5. Thoat chuong trinh
=================================================
""")

    choice = input("Nhap lua chon cua ban: ").strip()

    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap so nguyen")
        continue

    choice = int(choice)

    if choice == 1:
        print("""
--- THEM BAI HAT ---
1. Them vao cuoi danh sach
2. Chen vao vi tri cu the
""")

        sub_choice = input("Nhap lua chon: ").strip()

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen")
            continue

        sub_choice = int(sub_choice)

        song_name = input("Nhap ten bai hat: ").strip()

        if sub_choice == 1:
            playlist.append(song_name)

            print(f"Da them bai hat '{song_name}' vao danh sach")
            print(f"So luong bai hat hien tai: {len(playlist)}")

        elif sub_choice == 2:
            position = input("Nhap vi tri muon chen: ").strip()

            if not position.isdigit():
                print("Vi tri khong hop le")
                continue

            position = int(position)

            if position < 1 or position > len(playlist) + 1:
                print("Vi tri khong hop le")
                continue

            playlist.insert(position - 1, song_name)

            print(f"Da chen bai hat '{song_name}' vao vi tri {position}")
            print(f"So luong bai hat hien tai: {len(playlist)}")

        else:
            print("Lua chon khong hop le")

    elif choice == 2:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n--- DANH SACH PHAT ---")

        for index, song in enumerate(playlist, start=1):
            print(f"{index}. {song}")

        print(f"\nTong so bai hat: {len(playlist)}")

    elif choice == 3:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("""
--- XOA BAI HAT ---
1. Xoa theo ten bai hat
2. Xoa theo so thu tu
""")

        sub_choice = input("Nhap lua chon: ").strip()

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen")
            continue

        sub_choice = int(sub_choice)

        if sub_choice == 1:
            song_name = input("Nhap ten bai hat can xoa: ").strip()

            if song_name in playlist:
                playlist.remove(song_name)
                print(f"Da xoa bai hat '{song_name}' khoi danh sach")
            else:
                print("Khong tim thay bai hat trong danh sach phat.")

        elif sub_choice == 2:
            position = input("Nhap so thu tu bai hat can xoa: ").strip()

            if not position.isdigit():
                print("Vi tri khong hop le")
                continue

            position = int(position)

            if position < 1 or position > len(playlist):
                print("Vi tri khong hop le")
                continue

            removed_song = playlist.pop(position - 1)

            print(f"Da xoa bai hat '{removed_song}' khoi danh sach")

        else:
            print("Lua chon khong hop le")

    elif choice == 4:
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("""
--- SAP XEP VA TRICH XUAT DANH SACH ---
1. Sap xep danh sach theo bang chu cai A-Z
2. Hien thi 3 bai hat dau tien
""")

        sub_choice = input("Nhap lua chon: ").strip()

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen")
            continue

        sub_choice = int(sub_choice)

        if sub_choice == 1:
            playlist.sort()

            print("\nDanh sach sau khi sap xep:")

            for index, song in enumerate(playlist):
                print(f"{index+1}. {song}")

        elif sub_choice == 2:
            print("\n--- 3 BAI HAT DAU TIEN ---")

            first_three = playlist[:3]

            for index, song in enumerate(first_three):
                print(f"{index+1}. {song}")

        else:
            print("Lua chon khong hop le")

    elif choice == 5:
        print("Cam on ban da su dung dich vu. Tam biet!")
        break

    else:
        print("Lua chon khong hop le")