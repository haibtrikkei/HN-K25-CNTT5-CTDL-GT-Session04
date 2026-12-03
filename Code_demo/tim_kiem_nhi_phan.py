products = [
	["p01","Máy tính",12000000],
	["p02","Tivi",5000000],
	["p03","Tủ lạnh",10000000],
	["p04","Xe máy",25000000],
	["p05","Điện thoại",8000000]
]
""" Hàm đệ quy hiển thị danh sách """
def show_products(products):
    if not products:
        return
    print(products[0])
    show_products(products[1:])

print("Danh sách các sản phẩm: ")
show_products(products)

""" Sắp xếp danh sách tăng dần theo giá """
products.sort(key=lambda p: p[2])
print("\nDanh sách sắp xếp giảm dần theo giá: ")
show_products(products)

""" Tìm kiếm giá theo nhị phân """
def search_by_price(low, hight, products, price):
    if low > hight:
        return None
    
    mid = (low+hight)//2

    if price == products[mid][2]:
        return products[mid]

    if price > products[mid][2]:  
        """Tìm khoảng trên của mid """
        return search_by_price(mid+1, hight, products, price)
    else:
        """ Tìm khoảng dưới của mid """
        return search_by_price(low, mid-1, products, price)

price = int(input("Nhập vào giá sản phẩm cần tìm: "))
found = search_by_price(0,len(products)-1, products, price)

if not found:
    print(f"Không tìm thấy sản phẩm nào có giá: {price}")
else:
    print(f"Tìm thấy sản phẩm: ")
    print(found)
    