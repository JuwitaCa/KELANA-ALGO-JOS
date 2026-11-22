import pandas as pd
import os
import csv
from tabulate import tabulate


file = "transaksi.csv"

# Membuat file CSV beserta header (mode 'w', tanpa list/dictionary)
if not os.path.exists(file):
    with open(file, 'w') as f:
        f.write("password,username,Nama,Alat,Jumlah,Harga,Total\n")


# Menambah transaksi
def tambah_transaksi():
    print("\n=== TAMBAH TRANSAKSI ===")

    password = input("password: ").strip()
    username = input("username: ").strip()
    nama = input("Nama Penyewa: ").strip()
    alat = input("Nama Alat: ").strip()

    # Validasi isian tidak boleh kosong
    if password == "" or nama == "" or alat == "":
        print("password,username,nama, dan alat tidak boleh kosong!")
        return

    # Koma akan merusak format CSV, jadi diganti spasi
    nama = nama.replace(",", " ")
    alat = alat.replace(",", " ")
    password = password.replace(",", "")
    username = username.replace(",", " ")
     

    # Cek password agar tidak ada yang kembar
    data = pd.read_csv(file)
    if (data["PD"].astype(str) == password).any():
        print("password sudah dipakai, gunakan password lain!")
        return

    try:
        jumlah = int(input("Jumlah Alat: "))
        harga = int(input("Harga Sewa: "))

        if jumlah <= 0 or harga <= 0:
            print("Jumlah dan harga harus lebih dari 0!")
            return

    except ValueError:
        print("Masukkan angka yang benar!")
        return

    total = jumlah * harga

    # Menambahkan transaksi ke file (mode 'a' / append)
    with open(file, 'a') as f:
        f.write(f"{password},{username} {nama},{alat},{jumlah},{harga},{total}\n")

    print("\nTransaksi berhasil disimpan!")
    print("Total Biaya: Rp", total)


# Menampilkan transaksi
# Menampilkan transaksi secara vertikal
def tampilkan_transaksi():
    print("\n=== DAFTAR TRANSAKSI KELANA ===")

    data = pd.read_csv(file)

    if data.empty:
        print("Belum ada transaksi.")
    else:
        for index, row in data.iterrows():
            print(f"\n--- Transaksi ke-{index + 1} ---")
            print(f"Password: {row['password']}")
            print(f"username: {row['username']}")
            print(f"Nama Penyewa : {row['Nama']}")
            print(f"Nama Alat    : {row['Alat']}")
            print(f"Jumlah Alat  : {row['Jumlah']}")
            print(f"Harga Sewa   : Rp {row['Harga']}")
            print(f"Total Biaya  : Rp {row['Total']}")

# Menu transaksi
def menu_transaksi():
    while True:
        print("\n===== TRANSAKSI KELANA =====")
        print("1. Tambah Transaksi")
        print("2. Tampilkan Transaksi")
        print("3. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_transaksi()

        elif pilihan == "2":
            tampilkan_transaksi()

        elif pilihan == "3":
            print("Terima kasih!")
            break

        else:
            print("Pilihan tidak valid!")


# Menjalankan program
if __name__ == "__main__":
    menu_transaksi()