product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]
while True:
    print("===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i+1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Đổi trả: {product['returned']} | "
                    f"Giảm giá: {product['discount']}% | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                quantity_buy = input("Nhập số lượng khách mua: ").strip()
                if not quantity_buy.isdigit():
                    print("Số lượng mua phải là số nguyên dương")
                    break
                quantity_buy = int(quantity_buy)
                if quantity_buy <= 0:
                    print("Số lượng mua phải là số nguyên dương")
                elif quantity_buy > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                else:
                    price_after_discount = (
                        product["price"]* (100 - product["discount"])/ 100)
                    total_money = price_after_discount * quantity_buy
                    product["quantity"] -= quantity_buy
                    product["sold"] += quantity_buy
                    print(f"Tổng tiền khách cần thanh toán: {int(total_money)} VNĐ")
                break
        if not found:
            print("Không tìm thấy sản phẩm cần bán")
    # Đổi trả sản phẩm
    elif choice == "3":
        product_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                quantity_return = input("Nhập số lượng đổi/trả: ").strip()
                if not quantity_return.isdigit():
                    print("Số lượng đổi/trả phải là số nguyên dương")
                    break
                quantity_return = int(quantity_return)
                if quantity_return <= 0:
                    print("Số lượng đổi/trả phải là số nguyên dương")
                elif quantity_return > product["sold"]:
                    print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                else:
                    refund_price = (product["price"]* (100 - product["discount"])/ 100)
                    refund_money = refund_price * quantity_return
                    product["sold"] -= quantity_return
                    product["quantity"] += quantity_return
                    product["returned"] += quantity_return
                    print(
                        f"Số tiền hoàn lại cho khách: {int(refund_money)} VNĐ"
                    )
                break
        if not found:
            print("Không tìm thấy sản phẩm cần đổi trả")
    elif choice == "4":
        product_id = input(
            "Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                discount = input("Nhập phần trăm giảm giá: ").strip()
                if not discount.isdigit():
                    print("Phần trăm giảm giá không hợp lệ")
                    break
                discount = int(discount)
                if discount < 0 or discount > 70:
                    print("Phần trăm giảm giá không hợp lệ")
                else:
                    product["discount"] = discount
                    print("Cập nhật giảm giá thành công")
                break
        if not found:
            print("Không tìm thấy sản phẩm")

    elif choice == "5":
        product_id = input( "Nhập mã sản phẩm cần nhập thêm: " ).strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                quantity_import = input("Nhập số lượng nhập thêm: ").strip()
                if not quantity_import.isdigit():
                    print("Số lượng nhập thêm phải là số nguyên dương")
                    break
                quantity_import = int(quantity_import)
                if quantity_import <= 0:
                    print("Số lượng nhập thêm phải là số nguyên dương")
                else:
                    product["quantity"] += quantity_import
                    print("Nhập hàng thành công")
                break
        if not found:
            print("Không tìm thấy sản phẩm")

    elif choice == "6":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")