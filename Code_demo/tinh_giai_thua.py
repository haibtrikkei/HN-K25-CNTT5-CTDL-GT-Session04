def giaithua(n):
    if n<=1:
        return 1
    return n * giaithua(n-1)

number = int(input("Nhập vào 1 số nguyên dương: "))
print(f"Giai thừa {number} != {giaithua(number)}")