import sys

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def main():
    arr = []
    
    while True:
        print("\n================ MENU ================")
        print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
        print("2. In ra giá trị các phần tử đang quản lý")
        print("3. In ra giá trị các phần tử chẵn và tính tổng")
        print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
        print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
        print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
        print("7. Thêm một phần tử vào vị trí chỉ định")
        print("8. Thoát")
        print("======================================")
        
        try:
            choice = input("Lựa chọn của bạn: ").strip()
            if not choice:
                continue
            choice = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại số từ 1 đến 8.")
            continue
            
        if choice == 1:
            try:
                n = int(input("Nhập số lượng phần tử: "))
                if n < 0:
                    print("Số lượng phần tử không hợp lệ.")
                    continue
                arr = []
                for i in range(n):
                    val = int(input(f"Nhập phần tử thứ {i + 1}: "))
                    arr.append(val)
            except ValueError:
                print("Dữ liệu nhập vào phải là số nguyên.")
                
        elif choice == 2:
            if not arr:
                print("Mảng đang rỗng.")
            else:
                print("Các phần tử đang quản lý:", arr)
                
        elif choice == 3:
            evens = [x for x in arr if x % 2 == 0]
            print("Các phần tử chẵn:", evens)
            print("Tổng các phần tử chẵn:", sum(evens))
            
        elif choice == 4:
            if not arr:
                print("Mảng rỗng, không có giá trị lớn nhất và nhỏ nhất.")
            else:
                print("Giá trị lớn nhất:", max(arr))
                print("Giá trị nhỏ nhất:", min(arr))
                
        elif choice == 5:
            primes = [x for x in arr if is_prime(x)]
            print("Các phần tử là số nguyên tố:", primes)
            print("Tổng các số nguyên tố:", sum(primes))
            
        elif choice == 6:
            try:
                val = int(input("Nhập số cần thống kê: "))
                count = arr.count(val)
                print(f"Số {val} xuất hiện {count} lần trong mảng.")
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ.")
                
        elif choice == 7:
            try:
                val = int(input("Nhập giá trị cần thêm: "))
                idx = int(input(f"Nhập vị trí chỉ định (từ 0 đến {len(arr)}): "))
                if 0 <= idx <= len(arr):
                    arr.insert(idx, val)
                    print("Thêm phần tử thành công.")
                else:
                    print("Vị trí nằm ngoài phạm vi của mảng.")
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ.")
                
        elif choice == 8:
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 8.")

if __name__ == "__main__":
    main()
