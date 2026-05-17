# nhập số phần tử
n = int(input("Nhập n: "))

# kiểm tra n hợp lệ
if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

else:
    a = []
    
    # nhập mảng
    for i in range(n):
        x = float(input(f"Nhập phần tử thứ {i}: "))
        a.append(x)

    # đếm số âm
    dem = 0

    for i in a:
        if i < 0:
            dem += 1

    print(dem)
