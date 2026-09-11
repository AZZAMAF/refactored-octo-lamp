# 5 Soal Day 16: "The API & Module Navigator" (Menghubungkan Program ke Dunia Luar)
# Soal 1: "The Built-in Module Import" (Memanfaatkan Modul Bawaan)

#     Materi: Menggunakan modul bawaan Python (math atau random).

#     Soal:
#     Buat fungsi bernama pilih_pemenang(daftar_nama):
#         Lakukan import random.
#         Gunakan fungsi dari modul random (misal random.choice()) untuk memilih satu nama secara acak dari sebuah list nama-nama yang dikirimkan.
#         Return nama pemenang yang terpilih.

import random 

name = ["azzam","furqon","zen",'ale']
def chose_winner(list_name):
    the_winner =random.choice(list_name)
    return f'the  winner  is {the_winner}'

print(chose_winner(name))
    

# Soal 2: "The Custom Module Concept" (Memecah File / Modular Programming)

#     Materi: Memahami konsep import antar file Python buatan sendiri.

#     Soal:
#     Bayangkan lu punya dua file terpisah di folder yang sama:
#         File pertama bernama math_utils.py yang berisi fungsi penjumlahan:
#         Python
#         def tambah(a, b):
#             return a + b
#         Di file utama lu (main.py), bagaimana cara lu mengimpor fungsi tambah tersebut dari math_utils lalu menggunakannya untuk menjumlahkan 5 + 10? Tuliskan baris kode import dan pemanggilannya.

import math_utils

output = math_utils.add(12,12)
print(output)
# Soal 3: "The HTTP Request Simulation" (Dasar Request API)

#     Materi: Memahami konsep dasar pemanggilan API menggunakan modul populer requests (simulasi pengambilan data web).

#     Soal:
#     (Asumsikan library requests sudah ter-install)
#     Buat fungsi bernama ambil_data_api(url):

#         Lakukan import requests.
#         Lakukan requests.get(url) untuk mengambil data.
#         Ambil hasil datanya dalam format JSON dengan method .json().
#         Bungkus dengan try-except (atau tangkap status response) untuk jaga-jaga kalau URL-nya mati atau error. Return data JSON-nya jika berhasil.

import requests


url = 'https://jsonplaceholder.typicode.com/users'

try:
    respon = requests.get(url,timeout=5)
    respon.raise_for_status    
    
    data = respon.json()
    print("Data Successs to get:",data["title"])
except requests.exceptions.ConnectionError:
      print("Gagal terhubung! Periksa koneksi internet Anda atau cek penulisan URL.")
except requests.exceptions.Timeout:
     print("Waktu koneksi habis (Timeout). Server terlalu lama merespon.")    
except Exception  as e:
    print("Terjadi eror lainn:",e)


# Soal 4: "The JSON API Data Filter" (Mengolah Data Hasil API)

#     Materi: Menyaring data spesifik dari dictionary hasil response API.

#     Soal:
#     Misalkan lu dapet data dari API cuaca palsu berbentuk dictionary kayak gini:
#     Python

    data_cuaca = {
        "kota": "Jakarta",
        "suhu": 32,
        "kondisi": "Cerah Berawan",
        "kelembapan": 75
    }

#     Buat fungsi bernama format_info_cuaca(data):

#         Ambil nilai "kota" dan "suhu" dari dictionary tersebut.

#         Return string dengan format: "Cuaca di [kota] saat ini [suhu] derajat Celsius."



def format_info_cuaca(data):
    take_city_suhu = ["kota","suhu"]
    public_data = {k:v for k,v in data.items() if k in take_city_suhu}
    # kenapa k:v ini gak langusng aja di dalam for kan keambil juga toh sebagai key nya kenapa harus di tambahin ini
    # berati fungsi untuk sebagai variabel kah or repertasi dari key nya itu, makanmya di condition if di jalinin dua key itu gak satu doang
    # k:v = itruksi untuk python agar mengerti ini akan di jaidkan dictionary
    # Ya, k dan v adalah variabel sementara (placeholder).
    return public_data

print(format_info_cuaca(data_cuaca))
    


# Soal 5: "The Error Handling API Call" (API yang Tahan Banting)

#     Materi: Menggabungkan Error Handling (try-except) dengan pemanggilan API eksternal.

#     Soal:
#     Buat fungsi bernama cek_koneksi_aman(url_api):

#         Coba lakukan request ke URL menggunakan requests.get(url_api, timeout=3).

#         Jika berhasil terkoneksi, return string: "Koneksi ke server berhasil!".

#         Jika terjadi error koneksi atau timeout (gunakan except Exception as e:), return string: "Gagal terhubung ke server: [pesan_error]".

import requests

url = 'https://dummyjson.com'

def safe_connection(url_api):
    try:
        response = requests.get(url_api)
    except Exception  as e:
        print("Terjadi eror lainn:",e)

print(safe_connection(url))