# libs/thuvien_vemaybay.py

import csv
import os

FILE_PATH = "files/ds_ve.csv"


# 1. Khởi tạo file csv
def khoi_tao_file():
    if not os.path.exists("files"):
        os.makedirs("files")

    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Mã vẽ", "Tên khách hàng", "Loại vé", "Số lượng", "Thành Tiền"])


# 2. Nhập thông tin đặt vé
def nhap_ds_ve():
    ds = []
    n = int(input("Nhập số lượng vé cần nhập: "))

    for _ in range(n):
        ve = {}
        ve["Mã vẽ"] = input("Mã vé: ")
        ve["Tên khách hàng"] = input("Tên khách hàng: ")
        ve["Loại vé"] = int(input("Loại vé (1-Nội địa, 2-Quốc tế): "))
        ve["Số lượng"] = int(input("Số lượng: "))
        ve["Thành Tiền"] = 0
        ds.append(ve)

    return ds


# 3. Tính thành tiền
def tinh_thanh_tien(ds):
    for ve in ds:
        if ve["Loại vé"] == 1:
            gia = 1_200_000
        else:
            gia = 5_000_000

        tong = gia * ve["Số lượng"]

        if ve["Số lượng"] >= 5:
            tong *= 0.9  # giảm 10%

        ve["Thành tiền"] = int(tong)


# 4. Lưu danh sách vào file
def luu_file(ds):
    with open(FILE_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for ve in ds:
            writer.writerow(ve.values())


# 5. Sắp xếp giảm dần theo Thành tiền
def sap_xep_giam(ds):
    ds.sort(key=lambda x: x["Thành tiền"], reverse=True)


# 6. Hiển thị danh sách 
def hien_thi(ds):
    print("\nDANH SÁCH VÉ")
    for ve in ds:
        print(ve)
