print("—— CHƯƠNG TRÌNH QUẢN LÝ CHẤM CÔNG ——")

while True:

    num_employees = int(input("\nNhập số lượng nhân viên: "))


    for i in range(1, num_employees + 1):
        print(f"\nNhân viên {i}")
        name = input("Tên nhân viên: ")
        working_days = int(input("Số ngày đi làm: "))


        print("\nThông tin nhân viên:")
        print("Tên:", name)
        print("Số ngày đi làm:", working_days)


        if working_days < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")


    choice = input("\nTiếp tục chương trình? (y/n): ").lower()
    if choice == "n":
        print("Chương trình kết thúc")
        break