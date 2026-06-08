inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    """Thêm sản phẩm vào kho
    Args: amount: Số lượng sản phẩm cần nhập thêm
    Returns: None"""
    global inventory_stock
    inventory_stock +=amount

def process_sale(quantity):
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    total_money = quantity*price
    sale_off =0
    if total_money >=1000:
        sale_off= total_money*0.1
    money_after_sale= total_money -sale_off
    vat =money_after_sale * 0.08
    final_total =money_after_sale +vat
    return total_money,sale_off,vat,final_total

def print_report():
    """Hiển thị báo cáo tồn kho và doanh thu hiện tại"""
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.2f}")

def main():
    global inventory_stock
    global total_revenue
    while True:
        print("""\n========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================""")
        choice =input("Chọn chức năng (1-4): ")
        if choice =="1":
            print("\n--- NHẬP HÀNG ---")
            try:
                amount =int(input("Nhập số lượng sản phẩm muốn thêm: "))
                if amount <=0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                add_stock(amount)
                print(f"Đã nhập thành công {amount} sản phẩm.")
                print(f"Tồn kho hiện tại:{inventory_stock}")
            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")
        elif choice =="2":
            print("\n--- BÁN HÀNG ---")
            try:
                quantity =int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))

                if quantity <=0 or price <=0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                if not process_sale(quantity):
                    continue
                total_money,sale_off,vat,final_total =(calculate_final_price(quantity, price))
                inventory_stock -= quantity
                total_revenue += final_total
                print("-> Hóa đơn chi tiết:")
                print(f"Số lượng: {quantity} | Đơn giá: ${price}")
                print(f"Tạm tính: ${total_money}")
                print(f"Giảm giá (10%): ${sale_off}")
                print(f"Thuế VAT (8%): ${vat}")
                print(f"Tổng thanh toán: ${final_total}")
                print("Đã bán thành công!")
            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")
        elif choice =="3":
            print_report()
        elif choice =="4":
            print("Đang lưu dữ liệu...")
            print("Thoát chương trình thành công!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")
main()