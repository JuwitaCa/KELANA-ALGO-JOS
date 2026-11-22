import csv
import os
import pandas as pd
from tabulate import tabulate

from code02 import FILE_PENYEWA

def register():
    print("\n--- REGISTRASI AKUN ---")

    username = input("Masukkan username baru: ").strip()
    if not username:
            print("Username tidak boleh kosong!")
            return
    # cek apakah username sudah ada
    if os.path.exists('data_user.csv'):
        with open('data_user.csv', "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            header = next(reader, None) # melewati header 
            if header is not None and "username" in header:
                for baris in reader:
                    if len(baris) >= 1 and baris [0].strip() == username:
                        print("\nUsername sudah terdaftar! Gunakan username lain.")
                    return
    while True:
        password = input("Masukkan password baru: ").strip()
        
        if len(password) < 5:
            print("Password terlalu pendek! Minimal harus 5 karakter.")
            continue 

        nama = input("Masukkan nama lengkap: ").strip()
            
        try:
                umur = int(input("Masukkan umur: "))
        except ValueError:
                print("Umur harus berupa angka!")
        if umur < 18:
                print("\nMaaf, Anda belum cukup umur untuk mendaftar.")
                return False
        
        NIK = input("Masukkan NIK: ").strip()
        if len(str(NIK)) != 16:
            print("\nMaaf, NIK harus terdiri dari 16 digit maka pendaftaran dihentikan.")
            return False

        alamat = input("Masukkan alamat: ").strip()

        # Mengecek keberadaan file CSV
        file_exists = os.path.exists('data_user.csv')

        with open('data_user.csv', 'a', newline='') as file:
            writer = csv.writer(file)

            if not file_exists:
                file.write("username,password,nama,umur,NIK,alamat,role\n")  # Menulis header jika file baru dibuat

            file.write(f"{username},{password},{nama},{umur},{NIK},{alamat},user\n")  # Menulis data pengguna baru
        print("Registrasi berhasil! Silakan login.")
        return True


# Fungsi login
def login():
    print("\n--- PILIH MENU LOGIN ---")
    print("1. Login sebagai Admin")
    print("2. Login sebagai Pengguna")
    target_role = ""
    
    pilihan_role = input("Pilih jenis login (1/2): ").strip()
    
    if pilihan_role == "1":
        target_role = "admin"
        print("\n--- Login Admin ---")
    elif pilihan_role == "2":
        target_role = "user"
        print(f"\n--- Login Pengguna ---")
    else:
        print("Pilihan tidak valid!")
        return None

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    # Membaca file data_user.csv menggunakan DictReader
    with open('data_user.csv', "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        for baris in reader:
            if len(baris) >= 7:
              if baris[0] == username and baris[1] == password and baris[6] == target_role:
                    print(f"\nLogin berhasil! Selamat datang, {username}.")
                    return target_role

    print(f"\nLogin gagal! Username, password salah, atau Anda bukan seorang {target_role}.")
    return None


def menu_customer():
    while True:
        print("\n=== MENU CUSTOMER ===")
        print("1. Jadwal Persewaan")
        print("2. Tampilkan Seluruh Data")
        print("3. Ubah Data")
        print("4. Hapus data")
        print("5. Leave")
        pilihan = input("Pilih menu (1/2/3/4/5): ")
    
        if pilihan == '1':
            tambah_data()
        elif pilihan == '2':
            print("--- KAMU MAU MENU APAA ? ---")
            print("a. Menu Satu-satu")
            print("b. Menu Rame-rame")
            print("c. Menua bersamamu")
            pilih_menu = input("Pilih menu (a/b/c): ")
            if pilih_menu == 'a':
                stok_data()
            elif pilih_menu == 'b':
                print()
           
        elif pilihan == '3':
            ubah_data()
        elif pilihan == '4':
            hapus_data()
        elif pilihan == '5':
            break
        else:
            print("Pilihan tidak ada.")
    

def show_data():
    df = pd.read_csv(r'C:\PROJECT ALGO SEMS 1\data_penyewa.csv')
    print(df)

    if df.empty:
            print("Belum ada data penyewa.")
            return
    
    for _, row in df.iterrows():
        print(f"{row['Nama']}= {row['Alat Penyewa']}, {row['Tanggal Sewa']}")
    

def tambah_data():
    nama = input("Masukkan nama : ").strip()
    alat_penyewa = input("Masukkan alat penyewa : ").strip()
    tanggal_sewa = input("Masukkan tanggal sewa : ").strip()

    perlu_header = not os.path.exists(FILE_PENYEWA) or os.path.getsize(FILE_PENYEWA) == 0
    if perlu_header:
        folder = os.path.dirname(FILE_PENYEWA)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(FILE_PENYEWA, mode="w", encoding="utf-8") as file:
            file.write("Nama,Alat Penyewa, Durasi Sewa\n")

    with open(FILE_PENYEWA, mode="a", encoding="utf-8") as file:
        file.write(f"{nama}, {alat_penyewa}, {tanggal_sewa}\n")

    print("Data berhasil ditambahkan!")


# Stok barang di toko
def stok_data():
    with open("data_camping.csv" "data_hiking.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        header_csv = next(reader, None)

        if header_csv is None:
            print("Belum ada data.")
            return

        for baris in reader:
            if len(baris) >= 3:
                no = baris[0].strip()
                produk = baris[1].strip()
                harga = baris[2].strip()

                if harga.isdigit():
                    sewa = f"Rp {int(harga):,}".replace(",", ".")
                else:
                    sewa = harga if harga else "-"


    header = ["No", "Nama Produk", "Sewa/Hari"]
    print(tabulate(headers=header, tablefmt="simple"))

def ubah_data():
    nama = input("Masukkan Nama yang ingin diubah: ").strip()
    df = pd.read_csv(FILE_PENYEWA)

    if nama not in df["Nama"].values:
        print("Nama tidak ditemukan.")
        return

    alat_penyewa_baru = input("Masukkan Alat Penyewa baru: ").strip()
    tanggal_sewa_baru = input("Masukkan Tanggal Sewa baru: ").strip()

    df.loc[df["Nama"] == nama, "Alat Penyewa"] = alat_penyewa_baru
    df.loc[df["Nama"] == nama, "Tanggal Sewa"] = tanggal_sewa_baru
    df.to_csv(FILE_PENYEWA, index=False)
    print("Data berhasil diubah!")


def hapus_data():
    nama = input("Masukkan Nama yang ingin dihapus: ").strip()
    df = pd.read_csv((r'C:\PROJECT ALGO SEMS 1\data_penyewa.csv'))
    df = df[df["Nama"] != nama]
    df.to_csv((r'C:\PROJECT ALGO SEMS 1\data_penyewa.csv'), index=False)
    print("Data berhasil dihapus!")

    try:
        df = pd.read_csv(r'C:\PROJECT ALGO SEMS 1\data_penyewa.csv')
    except FileNotFoundError:
        folder = os.path.dirname((r'C:\PROJECT ALGO SEMS 1\data_penyewa.csv'))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(r'C:\PROJECT ALGO SEMS 1\data_penyewa.csv', mode="w", encoding="utf-8") as file:
        file.write("Nama,Alat _enyewa, Tanggal Sewa\n")
    # except FileNotFoundError:


# Program utama
def main():
    while True:
        print("\n=== KELANA - KELOLA LAYANAN ALAT NANJAK & ALAM ===")
        print("\n=== PILIH REGISTER & LOGIN ===")
        print("1. Register (Daftar Akun)")
        print("2. Login (Masuk)")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ")

        if pilihan == '1':
            register()

        elif pilihan == '2':
            hasil_login = login()
            print("DEBUG ROLE:", repr(hasil_login))
            if hasil_login == "user":
                menu_customer()

        elif pilihan == '3':
            print("Terima kasih telah menggunakan program ini.")
            break

        else:
            print("\nPilihan tidak valid. Silakan masukkan angka 1, 2, atau 3.")




if __name__ == "__main__":
    main()
