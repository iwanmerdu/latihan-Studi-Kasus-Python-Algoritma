def main():
    print("=== APLIKASI HITUNG IMT ===")
    
    # 1. Input Data
    berat = float(input("Masukkan Berat Badan (kg): "))
    tinggi_cm = float(input("Masukkan Tinggi Badan (cm): "))
    
    # 2. Proses (Konversi & Rumus)
    tinggi_m = tinggi_cm / 100
    imt = berat / (tinggi_m ** 2)
    
    # 3. Logika Percabangan
    kategori = ""
    if imt < 18.5:
        kategori = "Kurang Berat Badan"
    elif 18.5 <= imt <= 24.9:
        kategori = "Normal (Ideal)"
    elif 25 <= imt <= 29.9:
        kategori = "Kelebihan Berat Badan"
    else:
        kategori = "Obesitas"
        
    # 4. Output
    print(f"\nSkor IMT Anda: {imt:.2f}")
    print(f"Kategori: {kategori}")

if __name__ == "__main__":
    main()
