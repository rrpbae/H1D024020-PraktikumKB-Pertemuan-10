import random

# 1. Metode Swap Mutation (Halaman 99)
def swap_mutation(kromosom):
    # Memastikan data berupa list agar bisa diubah nilainya
    kromosom = list(kromosom)
    
    # Memilih dua posisi indeks secara acak untuk ditukar
    posisi1, posisi2 = random.sample(range(len(kromosom)), 2)
    
    # Melakukan proses pertukaran (swap) nilai gen
    kromosom[posisi1], kromosom[posisi2] = kromosom[posisi2], kromosom[posisi1]
    return kromosom

# 2. Metode Inversion Mutation (Halaman 100)
def inversion_mutation(kromosom):
    kromosom = list(kromosom)
    
    # Memilih dua titik indeks untuk menentukan batas segmen yang dibalik
    posisi1 = random.randint(0, len(kromosom) - 2)
    posisi2 = random.randint(posisi1 + 1, len(kromosom) - 1)
    
    # Membalik urutan gen di dalam segmen tersebut (sudah dikonversi ke list sesuai modul)
    kromosom[posisi1:posisi2] = list(reversed(kromosom[posisi1:posisi2]))
    return kromosom

# 3. Metode Uniform Mutation (Halaman 100)
def uniform_mutation(kromosom, mutation_rate=0.1):
    kromosom = list(kromosom)
    
    # Memeriksa setiap gen sepanjang kromosom
    for i in range(len(kromosom)):
        # Jika angka acak kurang dari mutation_rate, lakukan mutasi balik nilai biner
        if random.random() < mutation_rate:
            kromosom[i] = 1 - kromosom[i] # Membalik nilai: 0 jadi 1, atau 1 jadi 0
    return kromosom

# Contoh penggunaan mandiri untuk pengujian file (Halaman 100)
if __name__ == "__main__":
    # Definisi contoh kromosom anak sebelum dimutasi
    anak1 = [0, 1, 1, 0, 1]
    
    # Menguji ketiga fungsi mutasi menggunakan salinan data anak1
    mutasi_anak1 = swap_mutation(anak1.copy())
    mutasi_anak2 = inversion_mutation(anak1.copy())
    mutasi_anak3 = uniform_mutation(anak1.copy())
    
    # Menampilkan hasil mutasi ke terminal (Halaman 100)
    print("\nAnak Setelah Mutasi:")
    print(f"Anak 1 (Swap Mutation): {mutasi_anak1}")
    print(f"Anak 2 (Inversion Mutation): {mutasi_anak2}")
    print(f"Anak 3 (Uniform Mutation): {mutasi_anak3}")