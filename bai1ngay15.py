# nhập mảng
a = list(map(int, input("Nhập các số: ").split()))

# kiểm tra các số >= 10
dem = 0

for i in a:
    if i >= 10:
        print(i, end=" ")
        dem += 1

# nếu không có số nào >= 10
if dem == 0:
    print("Không có số nào lớn hơn hoặc bằng 10")
