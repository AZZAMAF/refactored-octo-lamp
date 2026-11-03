# ============================================================
# LATIHAN UJIAN: REKURSI DAN STRUKTUR DATA PYTHON
# ============================================================
# Latihan ini menguji pemahaman tentang rekursi serta struktur
# data Python, khususnya list dan dictionary.
#
# Terdapat tiga soal dengan tingkat kesulitan bertahap.
# Tuliskan jawaban kode atau jelaskan logika penyelesaiannya
# di bawah setiap soal.


# ------------------------------------------------------------
# SOAL 1: REKURSI - HITUNG MUNDUR (COUNTDOWN)
# ------------------------------------------------------------
# Buat fungsi rekursif bernama hitung_mundur(n) yang menerima
# satu parameter berupa angka n.
#
# Aturan:
# 1. Jika n <= 0, cetak "Selesai!" lalu hentikan fungsi.
#    Kondisi ini disebut base case.
# 2. Jika n > 0, cetak nilai n, lalu panggil kembali fungsi
#    hitung_mundur dengan nilai n - 1. Ini disebut recursive step.
#
# Contoh pemanggilan:
#     hitung_mundur(3)
#
# Hasil yang diharapkan:
#     3
#     2
#     1
#     Selesai!

def hitung_mundur(n):
    if n <= 0:
        print(n)
        print("Selesai!")
    else:
        print(n)
        hitung_mundur(n - 1)
print(hitung_mundur(3))

# ------------------------------------------------------------
# SOAL 2: REKURSI - MEMBALIKKAN STRING
# ------------------------------------------------------------
# Buat fungsi rekursif bernama balik_kata(teks) untuk membalikkan
# urutan karakter dalam sebuah string.
#
# Contoh:
#     balik_kata("hi")      menghasilkan "ih"
#     balik_kata("python")  menghasilkan "nohtyp"
#
# Petunjuk:
# - Base case terjadi ketika panjang teks adalah 0 atau 1.
#   Pada kondisi tersebut, kembalikan teks apa adanya.
# - Recursive step mengambil karakter terakhir, lalu
#   menggabungkannya dengan hasil pemanggilan rekursif pada
#   sisa teks di bagian depan
print('NO 2', end=" |\n")

def balik_kata(teks):
    len_of_teks = len(teks)
    if len_of_teks <= 1 :
        # print(teks)
        return '\nSelesai'
    else:
        # print(teks)
        return teks[::-1] # ini gua dapet dari google biar reverse
        # teks[-1:]
        # print(teks)
        # return balik_kata(teks[-1]) + balik_kata(teks[-2])
print(balik_kata('hi'))


# ------------------------------------------------------------
# SOAL 3: LIST OF DICTIONARIES DAN SLICING
# ------------------------------------------------------------
# Perhatikan data nilai siswa berikut:
#
siswa = [
    {"nama": "Andi",  "nilai": 85},
    {"nama": "Budi",  "nilai": 45},
    {"nama": "Citra", "nilai": 90},
    {"nama": "Deni",  "nilai": 55},
]

# Buat fungsi pisah_kelulusan(data_siswa, batas_lulus) yang
# menerima data siswa dan nilai batas kelulusan.
#
# Fungsi harus mengembalikan sebuah dictionary dengan dua kunci:
# - "lulus": daftar nama siswa dengan nilai >= batas_lulus.
# - "remedial": daftar nama siswa dengan nilai < batas_lulus.
#
# Contoh hasil jika batas_lulus = 60:
#     {
#         "lulus": ["Andi", "Citra"],
#         "remedial": ["Budi", "Deni"],
#     }
def pisah_kelulusan(data_siswa, batas_lulus):
    data_output ={

    "Passed": [],
    "Remedial": [],

    }
    for data in data_siswa:
        if data["nilai"] >= batas_lulus:
            new_data = data["nama"]
            data_output["Passed"].append(new_data) 
        elif data["nilai"] < batas_lulus:
            new_data = data["nama"]
            data_output["Remedial"].append(new_data)
    return data_output      
        
        
print(pisah_kelulusan(siswa, 60))