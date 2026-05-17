# nhập số phần tử
n = int(input("Nhập n: "))

# kiểm tra n
if n < 0:
    print("Số lượng phần tử không được âm")

elif n == 0:
    print("Mảng không có phần tử")

else:
    a = []

    # nhập mảng ký tự
    for i in range(n):
        x = input(f"Nhập phần tử thứ {i}: ")
        a.append(x)

    tong = 0
    dem = 0

    # tính tổng các ký tự số
    for i in a:
        if i.isdigit():
            tong += int(i)
            dem += 1

    if dem == 0:
        print("Không có phần tử nào là số")
    else:
        print(tong)
