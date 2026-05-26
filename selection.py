import random

# 1. Fungsi Roulette Wheel Selection (Halaman 92)
def roulette_wheel_selection(populasi, fitness_populasi):
    total_fitness = sum(fitness_populasi)
    
    # Jika semua individu memiliki fitness 0 (semua melanggar kapasitas), pilih acak
    if total_fitness == 0:
        idx = random.randrange(len(populasi))
        return populasi[idx], idx
        
    # Menghitung probabilitas untuk tiap individu
    probabilitas = [fitness / total_fitness for fitness in fitness_populasi]
    
    # Membuat daftar probabilitas kumulatif
    kumulatif_prob = []
    kumulatif = 0
    for p in probabilitas:
        kumulatif += p
        kumulatif_prob.append(kumulatif)
        
    # Memutar roda (membangkitkan angka acak antara 0 dan 1)
    r = random.random()
    for i, kum_prob in enumerate(kumulatif_prob):
        if r <= kum_prob:
            return populasi[i], i # Mengembalikan individu terpilih dan indeksnya
            
    return populasi[-1], len(populasi)-1

# 2. Fungsi Tournament Selection (Halaman 93)
def tournament_selection(populasi, fitness_populasi, k=3):
    if len(populasi) < k:
        k = len(populasi)
        
    # Memilih k peserta turnamen secara acak dari populasi
    peserta_indices = random.sample(range(len(populasi)), k)
    peserta = [(populasi[i], fitness_populasi[i], i) for i in peserta_indices]
    
    # Mengurutkan peserta berdasarkan fitness secara menurun (tertinggi di awal)
    peserta.sort(key=lambda x: x[1], reverse=True)
    
    # Mengembalikan pemenang turnamen (fitness tertinggi) beserta indeks aslinya
    return peserta[0][0], peserta[0][2]

# Contoh penggunaan sesuai modul untuk testing (Halaman 93)
if __name__ == "__main__":
    # Definisi contoh populasi awal (berupa string untuk simulasi pengujian)
    populasi_awal = ['individu1', 'individu2', 'individu3', 'individu4']
    fitness_populasi = [10, 20, 30, 40]
    
    # Membuat salinan populasi dan fitness agar data asli tidak rusak saat dihapus
    available_populasi = populasi_awal.copy()
    available_fitness = fitness_populasi.copy()
    
    # Memilih Parent 1 menggunakan Roulette Wheel Selection
    parent1, idx1 = roulette_wheel_selection(available_populasi, available_fitness)
    
    # Menghapus parent1 yang terpilih agar tidak terpilih ganda sebagai parent2
    del available_populasi[idx1]
    del available_fitness[idx1]
    
    # Memilih Parent 2 menggunakan Tournament Selection dari sisa individu
    parent2, idx2 = tournament_selection(available_populasi, available_fitness, k=2)
    
    # Menampilkan hasil seleksi ke terminal (Halaman 93)
    print("\nParent Terpilih:")
    print(f"Parent 1: {parent1}")
    print(f"Parent 2: {parent2}")