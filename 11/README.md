# Laporan Praktikum Sistem Terdistribusi dan Terdesentralisasi

## Pertemuan 11: Sistem Terdesentralisasi, Blockchain dan Web 3.0

### Identitas

- Nama: **Diana Amelia**
- NIM: **255410042**
- Kelas: **Informatika-1**

## 1. Tujuan

Tujuan praktikum ini adalah:

1. Memahami konsep dasar sistem terdesentralisasi, blockchain, dan Web 3.0.
2. Memahami proses hashing menggunakan algoritma SHA-256.
3. Mengetahui struktur dan mekanisme kerja blok dalam blockchain.
4. Membuat dan menjalankan simulasi blockchain sederhana menggunakan Python.
5. Memahami hubungan antara hash blok sebelumnya dan hash blok berikutnya.
6. Mengenal Ethereum sebagai salah satu implementasi teknologi blockchain.
7. Membuat wallet menggunakan MetaMask.
8. Mengenal jaringan Ethereum Sepolia sebagai jaringan pengujian (testnet).
9. Memahami beberapa istilah dan perangkat pengembangan dalam ekosistem Web 3.0.

## 2. Dasar Teori

### 2.1 Sistem Terdesentralisasi

Sistem terdesentralisasi merupakan arsitektur yang mendelegasikan kontrol dan pengambilan keputusan kepada sekumpulan node yang saling terhubung. Sistem ini tidak bergantung pada satu otoritas pusat dalam menjalankan seluruh prosesnya.

### 2.2 Blockchain

Blockchain merupakan teknologi yang menyimpan data dalam bentuk blok yang saling terhubung. Setiap blok memiliki informasi tertentu dan hash yang digunakan untuk mengidentifikasi isi blok tersebut.

Setiap blok baru menyimpan hash dari blok sebelumnya sehingga membentuk suatu rantai yang saling berhubungan.

### 2.3 Hashing

Hashing merupakan proses mengubah suatu data atau teks menjadi nilai hash menggunakan algoritma tertentu.

Pada praktikum ini digunakan algoritma SHA-256 melalui library hashlib pada Python. Algoritma SHA-256 menghasilkan nilai hash sepanjang 256 bit atau 64 karakter hexadecimal.

### 2.4 Ethereum

Ethereum merupakan platform blockchain publik yang mendukung transaksi digital dan penggunaan smart contract. Ethereum juga dapat digunakan sebagai lingkungan pengembangan aplikasi terdesentralisasi atau Decentralized Applications (DApps).

## 3. Alat dan Bahan

- Laptop/PC
- Windows
- Python 3.14.7
- Visual Studio Code
- Python hashlib
- Mozilla Firefox/Browser
- MetaMask
- Ethereum Sepolia
- Chainlink Faucet
- GitHub

## 4. Langkah Pengerjaan

### 4.1 Praktikum 1 – Membuat Hash Menggunakan SHA-256

Pada tahap pertama dilakukan percobaan untuk menghasilkan hash dari sebuah teks menggunakan algoritma SHA-256.

Proses dilakukan langsung melalui Python Interactive Shell pada terminal Visual Studio Code tanpa membuat file Python tambahan.

Pertama, masuk ke direktori praktikum dan jalankan Python:

````cd 11
python
```

Setelah muncul tanda >>>, masukkan perintah berikut:

1. Mengimpor library hashlib

import hashlib

Perintah ini digunakan untuk mengakses fungsi hashing yang tersedia pada library hashlib.

2. Menentukan teks pertama

text = "UTDI"

Teks tersebut akan digunakan sebagai input dalam proses hashing.

3. Melakukan proses SHA-256

hash_object = hashlib.sha256(text.encode('utf-8'))

Perintah tersebut mengubah teks menjadi format byte menggunakan UTF-8, kemudian memprosesnya menggunakan algoritma SHA-256.

4. Mengubah hasil hash menjadi hexadecimal

hex_dig = hash_object.hexdigest()

5. Menampilkan hasil hash

print(f"SHA-256 Hash: {hex_dig}")

Hasil percobaan pertama:

SHA-256 Hash: e26d7d497c24e33ca2027102df133770c250847dd64280218fb7cb38a5127e64

Selanjutnya dilakukan percobaan kedua menggunakan teks:

text = "Fakultas Teknologi Informasi"
hash_object = hashlib.sha256(text.encode('utf-8'))
hex_dig = hash_object.hexdigest()
print(f"SHA-256 Hash: {hex_dig}")

Hasil percobaan kedua:

SHA-256 Hash: 55763386b23c14645c89874760dd19a42023e7b67b080e4d0d142ac82ef608fa

![Hasil Hashing](<images/1-Hasil hashing SHA-256.png>)

Analisis hasil:

Kedua teks menghasilkan nilai hash yang berbeda. Meskipun algoritma yang digunakan sama, perubahan input akan menghasilkan nilai hash yang berbeda.

Hal tersebut menunjukkan bahwa SHA-256 dapat digunakan untuk menghasilkan identitas digital dari suatu data. Dalam blockchain, hash berperan penting untuk menjaga integritas data dan membentuk hubungan antara blok.

## 5. Hasil Praktikum
````
