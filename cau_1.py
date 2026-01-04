# Câu 1 
# a. Hàm kiểm tra số Armstrong
def la_so_armstrong(n):
    chuoi = str(n)
    k = len(chuoi)
    tong = 0
    for ch in chuoi:
        tong += int(ch) ** k
    return tong == n
a = int(input("Nhập số nguyên dương n: "))
print(la_so_armstrong(a))

# b. Chương trình chính
K = int(input("Nhập số nguyên dương K: "))

tim_duoc = False
for i in range(K - 1, 0, -1):
    if la_so_armstrong(i):
        print("Số Armstrong lớn nhất nhỏ hơn K là:", i)
        tim_duoc = True
        break

if not tim_duoc:
    print("Không có số Armstrong nào nhỏ hơn K")
