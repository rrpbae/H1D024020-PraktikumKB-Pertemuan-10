# Praktikum Kecerdasan Buatan - Pertemuan 10

Repositori ini berisi implementasi **Algoritma Genetika (Genetic Algorithm)** untuk menyelesaikan **Knapsack Problem**, yaitu masalah optimasi pemilihan barang untuk memaksimalkan keuntungan tanpa melebihi kapasitas tempat penyimpanan (gudang/tas).

Implementasi ini dibuat menggunakan bahasa pemrograman Python dan terbagi menjadi beberapa file modular sesuai dengan tahapan dalam algoritma genetika. Parameter dan metode yang digunakan dalam implementasi ini disesuaikan dengan instruksi praktikum dan digit NIM (H1D024020).

## Struktur File dan Modul

Proyek ini terdiri dari beberapa file Python yang masing-masing menangani tugas spesifik dalam Algoritma Genetika:

1. **`main.py`**
   - Merupakan file utama (entry point) yang menjalankan keseluruhan proses algoritma genetika.
   - Mengintegrasikan semua tahapan (inisialisasi, evaluasi, seleksi, crossover, dan mutasi).
   - Menjalankan iterasi evolusi selama beberapa generasi.
   - Menggunakan `matplotlib` untuk memvisualisasikan perkembangan nilai fitness (tertinggi, terendah, rata-rata) dalam bentuk grafik.
   - Mencetak hasil akhir (solusi terbaik) ke terminal.

2. **`inisiasipopulasi.py`**
   - Berisi fungsi `inisialisasi_populasi()` untuk membangkitkan populasi awal secara acak.
   - Setiap individu (kromosom) direpresentasikan sebagai array biner (0 dan 1), di mana 1 berarti barang dipilih dan 0 berarti barang tidak dipilih.

3. **`EvaluasiFitness.py`**
   - Berisi fungsi `hitung_fitness()` untuk menghitung nilai kecocokan (fitness) dari setiap kromosom.
   - Fitness dihitung berdasarkan total keuntungan barang yang dipilih.
   - Memberikan penalti (fitness = 0) jika total bobot/ukuran barang melebihi kapasitas maksimal.

4. **`selection.py`**
   - Menyediakan metode seleksi orang tua (parent) untuk menghasilkan keturunan baru.
   - Terdapat implementasi `roulette_wheel_selection()` dan `tournament_selection()`.
   - `main.py` menggunakan **Roulette Wheel Selection** sesuai dengan aturan digit ke-1 NIM.

5. **`crossover.py`**
   - Menyediakan metode persilangan (crossover) untuk menggabungkan genetik dari dua orang tua.
   - Terdapat implementasi `one_point_crossover()`, `two_point_crossover()`, dan `uniform_crossover()`.
   - `main.py` menggunakan **One-Point Crossover** sesuai dengan aturan digit ke-2 NIM.

6. **`mutation.py`**
   - Menyediakan metode mutasi untuk menjaga keragaman genetik dan menghindari konvergensi prematur (local optima).
   - Terdapat implementasi `swap_mutation()`, `inversion_mutation()`, dan `uniform_mutation()`.
   - `main.py` menggunakan **Uniform Mutation** sesuai dengan aturan jumlah digit NIM.

7. **`pert10.pdf`**
   - Modul praktikum yang berisi teori dan instruksi implementasi algoritma genetika.

## Parameter Algoritma

Pengaturan parameter yang digunakan pada program utama (`main.py`):
- **Jumlah Generasi:** 50
- **Jumlah Populasi:** 20 individu
- **Probabilitas Crossover:** 0.5 (50%)
- **Probabilitas Mutasi:** 0.1 (10%)
- **Kapasitas Maksimal:** 15 (Ukuran Gudang)
- **Jumlah Barang (Gen):** 5 barang

## Cara Menjalankan Program

### Prasyarat
Pastikan Anda telah menginstal pustaka yang dibutuhkan (terutama untuk visualisasi data):
```bash
pip install matplotlib numpy
```

### Eksekusi
Jalankan file `main.py` melalui terminal atau command prompt:
```bash
python main.py
```
atau
```bash
python3 main.py
```

### Output yang Dihasilkan
1. **Grafik Visualisasi:** Akan muncul jendela grafik matplotlib yang menunjukkan perkembangan nilai fitness dari generasi ke generasi.
2. **Hasil di Terminal:** Setelah jendela grafik ditutup (atau di terminal secara bersamaan), program akan mencetak hasil solusi terbaik yang ditemukan, yang meliputi:
   - Nilai Keuntungan Maksimal
   - Total Ukuran Barang
   - Daftar barang yang terpilih/harus dibeli

## Catatan Tambahan
File-file modular (`inisiasipopulasi.py`, `EvaluasiFitness.py`, dll) juga dapat dieksekusi secara mandiri untuk tujuan pengujian fungsi masing-masing modul. Contoh pengujian telah disertakan di dalam blok `if __name__ == "__main__":` pada masing-masing file tersebut.
