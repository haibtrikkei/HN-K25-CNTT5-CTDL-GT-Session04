def tong1denN(n):
    if n<1:
        return 0
    return n + tong1denN(n-1)

print(f"Tổng từ 1 đến 100 là: {tong1denN(100)}")