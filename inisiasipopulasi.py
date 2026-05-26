import random

# Fungsi untuk inisialisasi populasi secara acak (Halaman 82)
def inisialisasi_populasi(jumlah_populasi, jumlah_gen):
    populasi = []
    for i in range(jumlah_populasi):
        # Membuat kromosom dengan gen biner (0 atau 1) secara acak
        # 1 berarti barang dipilih, 0 berarti tidak dipilih
        kromosom = [random.randint(0, 1) for _ in range(jumlah_gen)]
        populasi.append(kromosom)
    return populasi

# Contoh penggunaan sesuai modul (Halaman 82-83)
if __name__ == "__main__":
    jumlah_populasi = 10  # Jumlah individu dalam populasi
    jumlah_gen = 5       # Jumlah barang (gen) dalam kromosom
    
    # Memanggil fungsi untuk membangkitkan populasi awal
    populasi_awal = inisialisasi_populasi(jumlah_populasi, jumlah_gen)
    
    # Menampilkan populasi awal ke terminal (Halaman 83)
    print("Populasi Awal:")
    for idx, individu in enumerate(populasi_awal):
        print(f"Individu {idx+1}: {individu}")