staffs = [
	{"NV01","Nguyễn Văn Bình",30000000},
	{"NV02","Trần Mạnh Cường",45000000},
	{"NV03","Lê Thanh Huyền",35000000},
	{"NV04","Nguyễn Đức Mạnh",20000000}
]

def show_staffs(staffs):
	if not staffs:
		return
	print(staffs[0])
	show_staffs(staffs[1:])

print("Danh sách nhân viên: ")
show_staffs(staffs)