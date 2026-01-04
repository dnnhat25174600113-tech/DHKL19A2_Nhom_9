# Câu 2

from libs.thuvien_vemaybay import *

ds_ve = []

khoi_tao_file()

while True:
    print("\n--- MENU ---")
    print("1. Nhập vé")
    print("2. Tính thành tiền")
    print("3. Lưu")
    print("4. Sắp xếp & Hiển thị")
    print("0. Thoát")

    chon = input("Chọn chức năng: ")

    if chon == "1":
        ds_ve = nhap_ds_ve()
    elif chon == "2":
        tinh_thanh_tien(ds_ve)
        print("Đã tính thành tiền!")
    elif chon == "3":
        luu_file(ds_ve)
        print("Đã lưu vào file!")
    elif chon == "4":
        sap_xep_giam(ds_ve)
        hien_thi(ds_ve)
    elif chon == "0":
        print("Thoát chương trình.")
        break
    else:
        print("Chọn sai, vui lòng chọn lại!")
