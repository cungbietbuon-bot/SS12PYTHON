cart_items = [
    {
        "id": "P001",
        "name": "Điện thoại iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Ốp lưng Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("===== QUẢN LÝ GIỎ HÀNG =====")
    print("1.Xem giỏ hàng")
    print("2.Thêm sản phẩm")
    print("3.Cập nhật số lượng")
    print("4.Xóa sản phẩm")
    print("5.Thoát")

    choice = input("Nhập lựa chọn(1-5): ")

    if choice == "1":
        tong_sl = 0
        tong_tien = 0

        print("Danh sách sản phẩm:")
        print("-" * 60)

        for item in cart_items:
            thanh_tien = item["number"] * item["price"]

            print("Mã:", item["id"])
            print("Tên:", item["name"])
            print("Số lượng:", item["number"])
            print("Đơn giá:", item["price"])
            print("Thành tiền:", thanh_tien)
            print("-" * 60)

            tong_sl += item["number"]
            tong_tien += thanh_tien

        print("Tổng số lượng:", tong_sl)
        print("Tổng tiền:", tong_tien)

    elif choice == "2":
        ma = input("Nhập mã sản phẩm: ")
        ten = input("Nhập tên sản phẩm: ")

        try:
            so_luong = int(input("Nhập số lượng: "))
            don_gia = int(input("Nhập đơn giá: "))

            if so_luong <= 0 or don_gia < 0:
                print("Dữ liệu không hợp lệ!")
                continue

            ton_tai = False

            for item in cart_items:
                if item["id"] == ma:
                    item["number"] += so_luong
                    ton_tai = True
                    print("Đã cộng thêm số lượng.")
                    break

            if ton_tai == False:
                cart_items.append({
                    "id": ma,
                    "name": ten,
                    "number": so_luong,
                    "price": don_gia
                })
                print("Thêm sản phẩm thành công!")

        except:
            print("Vui lòng nhập đúng dữ liệu!")

    elif choice == "3":
        ma = input("Nhập mã sản phẩm: ")

        try:
            so_luong_moi = int(input("Nhập số lượng mới: "))

            if so_luong_moi <= 0:
                print("Số lượng phải lớn hơn 0!")
                continue

            tim_thay = False

            for item in cart_items:
                if item["id"] == ma:
                    item["number"] = so_luong_moi
                    tim_thay = True
                    print("Cập nhật thành công!")
                    break

            if tim_thay == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        except:
            print("Dữ liệu không hợp lệ!")

    elif choice == "4":
        ma = input("Nhập mã sản phẩm cần xóa: ")

        tim_thay = False

        for item in cart_items:
            if item["id"] == ma:
                cart_items.remove(item)
                tim_thay = True
                print("Xóa thành công!")
                break

        if tim_thay == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Chương trình kết thúc.")
        break

    else:
        print("Vui lòng nhập từ 1 đến 5!")