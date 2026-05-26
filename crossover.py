import random

# 1. Metode One-Point Crossover (Halaman 96)
def one_point_crossover(parent1, parent2):
    # Memilih titik potong acak di antara gen (indeks 1 sampai n-1)
    titik_potong = random.randint(1, len(parent1) - 1)
    
    # Menggabungkan potongan gen parent1 dan parent2
    anak1 = parent1[:titik_potong] + parent2[titik_potong:]
    anak2 = parent2[:titik_potong] + parent1[titik_potong:]
    
    return anak1, anak2

# 2. Metode Two-Point Crossover (Halaman 97)
def two_point_crossover(parent1, parent2):
    # Memilih dua titik potong acak secara berurutan
    titik1 = random.randint(1, len(parent1) - 2)
    titik2 = random.randint(titik1 + 1, len(parent1) - 1)
    
    # Menukar segmen gen yang berada di antara titik1 dan titik2
    anak1 = parent1[:titik1] + parent2[titik1:titik2] + parent1[titik2:]
    anak2 = parent2[:titik1] + parent1[titik1:titik2] + parent2[titik2:]
    
    return anak1, anak2

# 3. Metode Uniform Crossover (Halaman 97)
def uniform_crossover(parent1, parent2):
    # Membuat pola masking acak biner sepanjang kromosom parent
    mask = [random.randint(0, 1) for _ in range(len(parent1))]
    anak1 = []
    anak2 = []
    
    for i in range(len(parent1)):
        if mask[i] == 0:
            # Jika mask bernilai 0, ambil gen asli dari masing-masing parent
            anak1.append(parent1[i])
            anak2.append(parent2[i])
        else:
            # Jika mask bernilai 1, tukar posisi gen antar parent
            anak1.append(parent2[i])
            anak2.append(parent1[i])
            
    return anak1, anak2

# Contoh penggunaan mandiri untuk pengujian file (Halaman 97)
if __name__ == "__main__":
    # Definisi contoh kromosom biner dari parent
    parent1 = [1, 0, 1, 1, 0]
    parent2 = [0, 1, 0, 0, 1]
    
    # Melakukan pengujian menggunakan One-Point Crossover sesuai modul
    anak1, anak2 = one_point_crossover(parent1, parent2)
    
    # Menampilkan hasil cetak anak ke terminal (Halaman 97)
    print("\nAnak Hasil Crossover:")
    print(f"Anak 1: {anak1}")
    print(f"Anak 2: {anak2}")