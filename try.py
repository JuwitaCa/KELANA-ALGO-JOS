import os
import csv
import regis

# ==========================================
def login():
    print("\n--- PILIH MENU LOGIN ---")
    print("1. Login sebagai Admin")
    print("2. Login sebagai Pengguna")
    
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

    # Membaca file users.csv menggunakan DictReader
    with open('users.csv', "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Mencocokkan username, password, DAN role yang dipilih
            if row["username"] == username and row["password"] == password and row["role"] == target_role:
                print(f"\nLogin berhasil! Selamat datang {target_role}, {username}.")
                return row["role"] 

    print(f"\nLogin gagal! Username, password salah, atau Anda bukan seorang {target_role}.")
    return None

def main():
    while True:
        print("\n=== KELANA - KELOLA LAYANAN ALAT NANJAK & ALAM ===")
        print("\n=== PILIH REGISTER & LOGIN ===")
        print("1. Register (Daftar Akun)")
        print("2. Login (Masuk)")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ")

        if pilihan == '1':
            print

        elif pilihan == '2':
            login()

        elif pilihan == '3':
            print("Terima kasih telah menggunakan program ini.")
            break

        else:
            print("\nPilihan tidak valid. Silakan masukkan angka 1, 2, atau 3.")


if __name__ == "__main__":
    main()