# nhập mảng
a = list(map(int, input("Nhập các số: ").split()))

# kiểm tra mảng rỗng
if len(a) == 0:
    print("Không có số lớn nhất")
else:
    max_value = a[0]
    vi_tri = 0

    for i in range(len(a)):
        if a[i] > max_value:
            max_value = a[i]
            vi_tri = i

    print("Số lớn nhất:", max_value)
    print("Vị trí:", vi_tri)
