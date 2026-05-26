# Data barang mula-mula (nama, harga/keuntungan, bobot) sesuai Modul 9 (Halaman 85)
barang = [
    ("Barang1", 60, 10),
    ("Barang2", 100, 20),
    ("Barang3", 120, 30),
    ("Barang4", 90, 25),
    ("Barang5", 70, 15)
]

kapasitas_tas = 50 # Kapasitas maksimum beban tas (Halaman 85)

# Fungsi untuk menghitung nilai fitness dari suatu kromosom (Halaman 85)
def hitung_fitness(kromosom, barang, kapasitas_tas):
    total_harga = 0
    total_bobot = 0
    
    # Memeriksa setiap gen di dalam kromosom
    for i in range(len(kromosom)):
        if kromosom[i] == 1: # Jika gen bernilai 1, artinya barang dipilih
            total_harga += barang[i][1] # Tambahkan keuntungan barang
            total_bobot += barang[i][2] # Tambahkan bobot barang
            
    # Jika total bobot melebihi kapasitas maksimum tas, beri penalti fitness = 0 (Halaman 85)
    if total_bobot > kapasitas_tas:
        return 0 
    else:
        return total_harga

# Contoh penggunaan mandiri untuk pengujian file (Halaman 86)
if __name__ == "__main__":
    # Definisi beberapa contoh populasi awal untuk testing
    populasi_awal = [
        [1, 0, 1, 0, 1], # Total bobot = 10+30+15 = 55 (Overweight -> Fitness harusnya 0)
        [0, 1, 0, 1, 0], # Total bobot = 20+25 = 45 (Aman -> Fitness harusnya 190)
        [1, 1, 0, 0, 1]  # Total bobot = 10+20+15 = 45 (Aman -> Fitness harusnya 230)
    ]
    
    # Menghitung nilai fitness menggunakan list comprehension
    fitness_populasi = [hitung_fitness(individu, barang, kapasitas_tas) for individu in populasi_awal]
    
    # Menampilkan hasil evaluasi ke terminal (Halaman 86)
    print("\nNilai Fitness:")
    for idx, fitness in enumerate(fitness_populasi):
        print(f"Individu {idx+1}: Fitness = {fitness}")