def thapphan_2_nhiphan(n):
    if n//2==0:
        return n
    return  str(thapphan_2_nhiphan(n//2)) + str(n%2)

number = int(input("Nhập vào 1 số nguyên dương: "))
print(f"Chuyển thành nhị phân: {number} = {thapphan_2_nhiphan(number)}")