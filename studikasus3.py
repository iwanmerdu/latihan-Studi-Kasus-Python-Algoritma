# Simulasi ATM Sederhana dengan Validasi dan Autentikasi
import os # Untuk membersihkan layar terminal

# Variabel Global untuk simulasi Database
saldo_nasabah = 1000000  # Saldo awal 1 Juta
pin_benar = "1234" # PIN yang benar

# Fungsi untuk membersihkan layar
def clear_screen():
    # Membersihkan layar terminal (Windows/Linux support)
    os.system('cls' if os.name == 'nt' else 'clear')

# Fungsi untuk autentikasi PIN
def login():
    """Fungsi untuk autentikasi sederhana"""
    
    percobaan = 0 # Hitung percobaan login
    # Looping hingga 3 kali percobaan
    while percobaan < 3:
        pin = input("Masukkan 4 digit PIN Anda: ")
        # Cek apakah PIN benar
        if pin == pin_benar:
            return True
        else:
            percobaan += 1
            print(f"PIN Salah! Sisa percobaan: {3 - percobaan}")
    return False
# Fungsi untuk menampilkan saldo
def info_saldo():
    """Menampilkan saldo dengan format Rupiah"""
    print(f"\n>>> Sisa Saldo Anda: Rp {saldo_nasabah:,}".replace(',', '.')) # Format Rupiah

# Fungsi untuk setor tunai
def setor_tunai():
    """Menambah saldo dengan validasi input positif"""
    global saldo_nasabah # Mengakses variabel global untuk diubah
    # Input nominal setor
    try:
        nominal = int(input("Masukkan nominal setor: Rp "))
        # Validasi input positif
        if nominal > 0:
            saldo_nasabah += nominal
            print("Setor tunai berhasil!")
            info_saldo()
        else:
            print("Error: Nominal harus lebih dari 0.")
    except ValueError:
        print("Error: Masukkan angka saja.")

# Fungsi untuk tarik tunai
def tarik_tunai():
    """Mengurangi saldo dengan validasi saldo cukup"""
    global saldo_nasabah
    try:
        nominal = int(input("Masukkan nominal tarik: Rp "))
        
        # Validasi Logika Bertingkat
        if nominal <= 0:
            print("Error: Nominal tidak valid.")
        elif nominal > saldo_nasabah:
            print("Gagal: Saldo tidak mencukupi.")
        else:
            saldo_nasabah -= nominal
            print("Penarikan berhasil. Silakan ambil uang Anda.")
            info_saldo()
            
    except ValueError:
        print("Error: Masukkan angka saja.")

# Fungsi utama dengan menu
def main_menu():
    """Loop utama aplikasi"""
    
    if not login(): # Cek autentikasi PIN
        print("Akun terkunci. Silakan hubungi CS.")
        return
# Jika login sukses, lanjut ke menu utama
    while True:
        print("\n=== ATM BERSAMA ===")
        print("1. Cek Saldo")
        print("2. Setor Tunai")
        print("3. Tarik Tunai")
        print("4. Keluar")
        
        pilihan = input("Pilih Menu (1-4): ")
        # Logika percabangan untuk menu
        if pilihan == '1':
            info_saldo()
        elif pilihan == '2':
            setor_tunai()
        elif pilihan == '3':
            tarik_tunai()
        elif pilihan == '4':
            print("Terima kasih telah menggunakan ATM Bersama.")
            break
        else:
            print("Pilihan tidak dikenal.")
# Akhir dari loop/menu utama
if __name__ == "__main__":
    # Entry point program
    main_menu()