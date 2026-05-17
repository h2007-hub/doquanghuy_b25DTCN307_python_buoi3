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
        print("Không phải dãy số fibonacci")
        return

    try:
        input_data = sys.stdin.read().split()
        if len(input_data) < n:
            return
        arr = [int(x) for x in input_data[:n]]
    except ValueError:
        return

    if n == 1:
        if arr[0] == 0 or arr[0] == 1:
            print("Là dãy số fibonacci")
        else:
            print("Không phải dãy số fibonacci")
        return

    if n == 2:
        if (arr[0] == 0 and arr[1] == 1) or (arr[0] == 1 and arr[1] == 1):
            print("Là dãy số fibonacci")
        else:
            print("Không phải dãy số fibonacci")
        return

    if not ((arr[0] == 0 and arr[1] == 1) or (arr[0] == 1 and arr[1] == 1)):
        print("Không phải dãy số fibonacci")
        return

    is_fib = True
    for i in range(2, n):
        if arr[i] != arr[i - 1] + arr[i - 2]:
            is_fib = False
            break

    if is_fib:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")

if __name__ == "__main__":
    main()
