""" Ban đầu để index = 2 """
def kt_nguyento(index, n):
    if n<2:
        return False
    if n==2:
        return True
    if index > int(n**0.5)+1:
        return True
    if n % index == 0:
        return False
    return kt_nguyento(index+1, n)

number = int(input("Nhập vào 1 số nguyên cần kiểm tra: "))
if kt_nguyento(2, number):
    print(f"Số {number} là số nguyên tố")
else:
    print(f"Số {number} không phải là số nguyên tố")