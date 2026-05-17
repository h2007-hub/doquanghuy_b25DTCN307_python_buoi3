# nhập số phần tử
n = int(input("Nhập n: "))

a = []

# nhập mảng ký tự
for i in range(n):
    x = input(f"Nhập ký tự thứ {i}: ")
    a.append(x)

# tìm ký tự số
dem = 0

for i in a:
    if i.isdigit():
        print(i, end=" ")
        dem += 1

# nếu không có ký tự số
if dem == 0:
    print("Không có ký tự số")
