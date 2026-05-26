import random
import matplotlib.pyplot as plt
import numpy as np

# Mengimpor fungsi-fungsi dari file modular
from inisiasipopulasi import inisialisasi_populasi
from EvaluasiFitness import hitung_fitness
from selection import roulette_wheel_selection # Seleksi RWS sesuai NIM digit ke-1
from crossover import one_point_crossover       # Crossover One-Point sesuai NIM digit ke-2
from mutation import uniform_mutation          # Mutasi Uniform sesuai hasil jumlah digit NIM

# Data 5 barang baru sesuai instruksi asisten praktikum (nama, keuntungan, ukuran)
barang = [
    ("Barang1", 10, 5),
    ("Barang2", 40, 4),
    ("Barang3", 30, 6),
    ("Barang4", 50, 3),
    ("Barang5", 35, 7)
]

# Ukuran Maksimal Gudang sesuai ketentuan asisten
kapasitas_gudang = 15

def run_ga_pert10(jumlah_generasi, jumlah_populasi, prob_crossover, prob_mutasi, kapasitas_tas):
    # Menentukan jumlah gen berdasarkan banyaknya barang baru (5 barang)
    jumlah_gen = len(barang)
    
    # 1. Inisialisasi populasi awal
    populasi = inisialisasi_populasi(jumlah_populasi, jumlah_gen)
    
    # List pelacak nilai fitness untuk plotting grafik
    best_fitness_list = []
    worst_fitness_list = []
    avg_fitness_list = []
    all_fitness = []
    
    # Variabel pelacak individu terbaik secara keseluruhan
    best_individu = None
    best_fitness_overall = -1
    
    # 2. Proses Evolusi
    for generasi in range(jumlah_generasi):
        # Evaluasi nilai fitness populasi saat ini dengan kapasitas gudang baru
        fitness_populasi = [hitung_fitness(individu, barang, kapasitas_tas) for individu in populasi]
        
        # Mencatat statistik untuk grafik
        best_fitness = max(fitness_populasi)
        worst_fitness = min(fitness_populasi)
        avg_fitness = sum(fitness_populasi) / len(fitness_populasi)
        
        best_fitness_list.append(best_fitness)
        worst_fitness_list.append(worst_fitness)
        avg_fitness_list.append(avg_fitness)
        all_fitness.append(fitness_populasi.copy())
        
        # Menyimpan solusi terbaik global
        if best_fitness > best_fitness_overall:
            best_fitness_overall = best_fitness
            index_best = fitness_populasi.index(best_fitness)
            best_individu = populasi[index_best].copy()
            
        new_populasi = []
        
        # 3. Pembentukan Populasi Baru
        while len(new_populasi) < jumlah_populasi:
            # Seleksi Orang Tua 1 menggunakan RWS (Sesuai NIM kamu)
            parent1, idx1 = roulette_wheel_selection(populasi, fitness_populasi)
            
            # Memastikan Orang Tua 2 berbeda indeks
            available_indices = [i for i in range(len(populasi)) if i != idx1]
            if not available_indices:
                available_indices = [i for i in range(len(populasi))]
                
            # Seleksi Orang Tua 2 menggunakan RWS
            parent2, _ = roulette_wheel_selection(
                [populasi[i] for i in available_indices], 
                [fitness_populasi[i] for i in available_indices]
            )
            
            # Crossover One-Point (Sesuai NIM kamu)
            if random.random() < prob_crossover:
                anak1, anak2 = one_point_crossover(parent1, parent2)
            else:
                anak1, anak2 = parent1[:], parent2[:]
                
            # Mutasi menggunakan Uniform Mutation (Wajib sesuai aturan NIM kamu)
            if random.random() < prob_mutasi:
                anak1 = uniform_mutation(anak1, mutation_rate=0.1)
            if random.random() < prob_mutasi:
                anak2 = uniform_mutation(anak2, mutation_rate=0.1)
                
            new_populasi.extend([anak1, anak2])
            
        populasi = new_populasi[:jumlah_populasi]
        
    # 4. Menampilkan Grafik Hasil Perkembangan Fitness
    plt.figure(figsize=(12, 7))
    
    for i in range(jumlah_generasi):
        x = [i + 1] * len(all_fitness[i])
        y = all_fitness[i]
        plt.scatter(x, y, color='gray', alpha=0.1)
        
    plt.plot(range(1, jumlah_generasi + 1), best_fitness_list, color='blue', label='Fitness Tertinggi')
    plt.plot(range(1, jumlah_generasi + 1), worst_fitness_list, color='yellow', label='Fitness Terendah')
    plt.plot(range(1, jumlah_generasi + 1), avg_fitness_list, color='red', label='Fitness Rata-rata')
    
    plt.title('Perkembangan Nilai Fitness (Pertemuan 10 - NIM H1D024020)')
    plt.xlabel('Generasi')
    plt.ylabel('Nilai Fitness')
    plt.legend()
    plt.grid(True)
    plt.show()
    
    # 5. Menampilkan Hasil Cetak Akhir di Terminal
    selected_items = [barang[i][0] for i in range(len(best_individu)) if best_individu[i] == 1]
    selected_value = hitung_fitness(best_individu, barang, kapasitas_tas)
    selected_weight = sum([barang[i][2] for i in range(len(best_individu)) if best_individu[i] == 1])
    
    print(f"\n================ TUGAS PERTEMUAN 10 ================")
    print(f"Nilai Keuntungan Maksimal : {selected_value}")
    print(f"Total Ukuran Barang       : {selected_weight} (Batas Gudang: {kapasitas_tas})")
    print("Barang yang Harus Dibeli  :")
    for item in selected_items:
        print(f"  - {item}")
    print(f"====================================================")

if __name__ == "__main__":
    # Menjalankan algoritma genetika dengan parameter 50 generasi
    run_ga_pert10(
        jumlah_generasi=50,
        jumlah_populasi=20,
        prob_crossover=0.5,
        prob_mutasi=0.1,
        kapasitas_tas=kapasitas_gudang
    )