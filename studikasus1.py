# Fungsi untuk mengambil input nilai dari pengguna
def input_nilai_mahasiswa():
    daftar_nilai = [] # Inisialisasi list kosong
    print("--- Masukkan Nilai (Ketik -1 untuk berhenti) ---")
    
    # Loop input hingga user memasukkan -1
    while True:
        # Cek validitas input
        try:
            # Mengambil input angka
            nilai = float(input(f"Masukkan nilai mahasiswa ke-{len(daftar_nilai)+1}: "))
            
            # Sentinel value: jika -1 program input berhenti
            if nilai == -1:
                break
            
            # Validasi range nilai 0-100
            if 0 <= nilai <= 100:
                # append berfungsi untuk menambahkan nilai ke list/Array
                daftar_nilai.append(nilai) # Tambahkan ke list/Array
            else:
                print("Error: Nilai harus antara 0 - 100!")
        # Tangani error input non-numerik   
        except ValueError:
            print("Error: Masukkan angka yang valid!")
       
       # Akhiri loop input jika user memasukkan -1     
    return daftar_nilai

# Fungsi untuk menghitung statistik kelas
def analisa_kelas(daftar_nilai):
    if not daftar_nilai: # Cek jika list kosong
        return 0, 0
    # Hitung rata-rata
    total_nilai = sum(daftar_nilai)
    rata_rata = total_nilai / len(daftar_nilai)
    
    # List/Array Comprehension / Filter untuk mencari yang lulus
    jumlah_lulus = 0
    # Hitung jumlah yang lulus (nilai >= 60)
    for n in daftar_nilai:
        # Logika percabangan untuk menentukan lulus atau tidak
        if n >= 60:
            jumlah_lulus += 1
       # else:
            # Tidak lulus, tidak perlu dihitung     
    return rata_rata, jumlah_lulus

# Main Program Utama
def main():
    print("=== SISTEM ANALISIS NILAI KELAS ===")
    
    # Langkah 1: Panggil fungsi input
    data_kelas = input_nilai_mahasiswa()
    
    # Langkah 2: Tampilkan Data Mentah
    print(f"\nData Nilai Masuk: {data_kelas}")
    
    # Langkah 3: Analisa Logika
    # len(data_kelas) untuk memastikan ada data
    if len(data_kelas) > 0:
        rata_rata, lulus = analisa_kelas(data_kelas)

        # Langkah 4: Output Hasil Analisis
        print("\n--- HASIL ANALISIS ---")
        print(f"Jumlah Mahasiswa : {len(data_kelas)}")
        print(f"Rata-rata Kelas  : {rata_rata:.2f}")
        print(f"Jumlah Lulus     : {lulus} orang")
        print(f"Jumlah Tidak Lulus: {len(data_kelas) - lulus} orang")
    else:
        print("Tidak ada data yang diinput.")

# Panggil fungsi main jika file dijalankan langsung
if __name__ == "__main__":
    main()