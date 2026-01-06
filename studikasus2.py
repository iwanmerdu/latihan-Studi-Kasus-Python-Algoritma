# Inisialisasi inventaris sebagai variabel global (List/Array)
inventaris = [] 

# Fungsi untuk menambah barang ke inventaris
def tambah_barang():
    # Ambil input nama barang dari user
    nama_barang = input("Masukkan nama barang: ")
    # Validasi agar tidak ada barang duplikat dengan percabangan
    if nama_barang in inventaris:
        print(f"Gagal: {nama_barang} sudah ada di inventaris.")
    else:
        inventaris.append(nama_barang)
        print(f"Sukses: {nama_barang} berhasil ditambahkan.")

# Fungsi untuk melihat semua barang di inventaris
def lihat_barang():
    print("\n--- DAFTAR INVENTARIS ---")
    # Cek jika inventaris kosong dengan percabangan
    if len(inventaris) == 0:
        print("(Inventaris Kosong)")
    else:
        # Enumerate : untuk mendapatkan index dan value sekaligus
        for index, item in enumerate(inventaris): # Looping/perulangan List/Array
            print(f"{index + 1}. {item}")

# Fungsi untuk mencari barang di inventaris
def cari_barang():
    keyword = input("Cari nama barang: ")
    ditemukan = False
    
    # Melakukan iterasi untuk pencarian
    for item in inventaris:
        if keyword.lower() in item.lower(): # Case insensitive/tidak sensitif huruf besar/kecil
            print(f"Ditemukan: {item}")
            ditemukan = True
        # else:
        #    Tidak ditemukan, lanjutkan pencarian    
    if not ditemukan:
        print("Barang tidak ditemukan.")

# Program Utama dengan Menu
def main():
    # Looping/menu utama
    while True:
        print("\n=== MENU GUDANG ===")
        print("1. Tambah Barang")
        print("2. Lihat Semua Barang")
        print("3. Cari Barang")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ")
        # Logika percabangan untuk menu
        if pilihan == '1':
            tambah_barang()
        elif pilihan == '2':
            lihat_barang()
        elif pilihan == '3':
            cari_barang()
        elif pilihan == '4':
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")
# Akhir dari loop/menu utama
if __name__ == "__main__":
    main()