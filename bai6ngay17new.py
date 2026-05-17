import sys

def main():
    try:
        line = sys.stdin.readline()
        if not line:
            return
        n = int(line.strip())
    except ValueError:
        return

    if n < 0:
        print("Số lượng phần tử không được nhỏ hơn 0")
        return
    elif n == 0:
        print("Mảng không có phần tử nào")
        return

    try:
        input_data = sys.stdin.read().split()
        if len(input_data) < n:
            return
        arr = [int(x) for x in input_data[:n]]
    except ValueError:
        return

    max1 = float('-inf')
    max2 = float('-inf')

    for x in arr:
        if x > max1:
            max2 = max1
            max1 = x
        elif x > max2 and x < max1:
            max2 = x

    if max2 == float('-inf'):
        print("Không có số lớn thứ hai")
    else:
        print(max2)

if __name__ == "__main__":
    main()
