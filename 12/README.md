# Laporan Praktikum Sistem Terdistribusi dan Terdesentralisasi

## Pertemuan 12: Teknologi P2P (Peer-to-Peer)

### Identitas

- Nama: **Diana Amelia**
- NIM: **255410042**
- Kelas: **Informatika-1**

## 1. Tujuan

1. Memahami komunikasi langsung antar-node menggunakan socket TCP.
2. Menjelaskan cara membuka port, menerima pesan, dan mengirim pesan pada aplikasi chat P2P.
3. Memahami pembagian penyimpanan dan pencarian data menggunakan simulasi Distributed Hash Table (DHT).
4. Membaca metadata penting dari file `.torrent`.
5. Mengubah program pembaca torrent agar nama file dapat diberikan sebagai argumen saat program dijalankan.

## 2. Dasar Teori

### 2.1 Peer-to-Peer

Peer-to-peer (P2P) adalah pola komunikasi ketika perangkat atau node berhubungan secara langsung tanpa harus selalu melewati server pusat. Sebuah node dapat bertindak sebagai server saat menerima koneksi dan sebagai client saat menghubungi peer lain. P2P dapat digunakan, antara lain, untuk berbagi file, aplikasi chat, dan permainan.

### 2.2 Socket TCP

Socket menyediakan antarmuka komunikasi melalui jaringan. Pada praktikum ini, `AF_INET` digunakan untuk alamat IPv4 dan `SOCK_STREAM` untuk koneksi TCP. TCP membangun koneksi sebelum data dikirim dan menyediakan aliran data yang andal. Proses server menunggu koneksi pada sebuah port, sedangkan proses client menghubungi alamat IP dan port server peer.

### 2.3 Distributed Hash Table

DHT adalah mekanisme untuk memetakan kunci data ke node yang bertanggung jawab menyimpan data tersebut. Pada simulasi ini, SHA-1 digunakan untuk menghasilkan ID 8-bit dari nama node dan nama file. Node diurutkan berdasarkan ID; data ditempatkan pada node pertama dengan ID yang lebih besar atau sama dengan key. Jika tidak ada node dengan ID yang mencukupi, pencarian kembali ke node pertama dalam ring.

### 2.4 Metadata Torrent

File `.torrent` berisi metadata untuk mengidentifikasi konten yang dibagikan, seperti alamat tracker, nama, ukuran, ukuran piece, dan hash dari bagian `info`. Metadata tersebut membantu client mengenali torrent serta memeriksa potongan data. Program praktikum membaca metadata; program ini tidak mengunduh file torrent.

## 3. Alat dan Bahan

- Komputer atau laptop dengan Python.
- Terminal atau PowerShell.
- Program `simple_chat.py`, `dht.py`, dan `read_torrent.py`.
- Library Python `bcoding` untuk membaca data bencoded pada file torrent.
- File `FreeBSD-15.0-RELEASE-amd64-bootonly.iso.torrent`.

## 4. Langkah Pengerjaan

### 4.1 Menjalankan Chat Antar-Node

Program chat dijalankan pada dua terminal. Terminal pertama menggunakan port lokal `5001` dan menghubungi `localhost:5002`; terminal kedua menggunakan port lokal `5002` dan menghubungi `localhost:5001`. Setelah koneksi terbentuk, pesan diketik pada masing-masing terminal dan diterima oleh peer yang terhubung.

Pada program, `terima_pesan()` membuat socket server, melakukan `bind()` pada `0.0.0.0` dan port lokal, lalu menggunakan `listen()` serta `accept()` untuk menunggu koneksi. Data diterima melalui `recv(1024)` dan diubah dari byte menjadi teks dengan `decode('utf-8')`. Sementara itu, `kirim_pesan()` membuat koneksi dengan `connect()` dan mengirim pesan melalui `sendall(pesan.encode('utf-8'))`. Thread server memungkinkan proses mendengarkan berjalan sementara bagian utama program mengatur koneksi keluar.

Screenshot memperlihatkan kedua proses terhubung melalui localhost. Pesan “saya diana amelia” dan “selamat mengerjakan praktikum” tampak diterima di sisi peer masing-masing, sehingga komunikasi dua arah berhasil diperagakan dengan dua proses yang masing-masing menjalankan fungsi server dan client.

![Uji chat antar-node](images/1-uji%20%20python%20simple_chat.py.png)

### 4.2 Menjalankan Simulasi DHT

Program membuat tiga node, menghitung ID tiap node, lalu mengurutkannya dalam ring. Hash key nama file digunakan untuk menentukan node tujuan penyimpanan maupun pencarian. Algoritma pemilihan node pada program dapat diringkas sebagai berikut:

1. Hitung key dari nama file dengan fungsi hash yang sama.
2. Telusuri node yang telah diurutkan berdasarkan ID.
3. Pilih node pertama dengan `node.id >= key`.
4. Jika tidak ada node yang memenuhi, pilih node pertama pada ring (wrap-around).
5. Saat pencarian, periksa penyimpanan lokal node tujuan; tampilkan konten jika key ditemukan, atau status gagal jika tidak ditemukan.

Pada simulasi ini, node ber-ID 92, 129, dan 217 tersusun sebagai Node C, Node A, dan Node B. File `tugas_jaringan.pdf` dan `foto_makrab.jpg` diarahkan ke Node A, sedangkan `source_code.py` diarahkan ke Node B. Pencarian `tugas_jaringan.pdf` dan `source_code.py` berhasil; pencarian `praktikum.py` diarahkan ke Node C tetapi gagal karena data tersebut belum disimpan.

![Hasil simulasi DHT](images/2-uji%20python%20dht.py.png)

### 4.3 Membaca Metadata Torrent

Program membuka file torrent dalam mode biner, membaca struktur bencoded menggunakan `bcoding`, kemudian menampilkan tracker dan metadata pada bagian `info`. Info hash dihitung dari hasil bencode bagian `info` menggunakan SHA-1. Jumlah pieces dihitung dengan membagi panjang byte `pieces` dengan 20, karena setiap hash piece pada format tersebut berukuran 20 byte.

Screenshot pertama menunjukkan program membaca file torrent yang ditentukan di dalam skrip. Hasilnya menampilkan tracker `udp://fosstorrents.com:6969/announce`, nama ISO FreeBSD, ukuran file `556255232` byte, ukuran piece `262144` byte, info hash `f9abad3a1b4956e7545d27e010af8faa416d0ae5`, dan total `2122` pieces. Informasi ini berasal dari metadata torrent, bukan dari proses mengunduh isi ISO.

![Uji pembacaan metadata dengan nama file di dalam skrip](images/3-uji%20python%20read_torrent.py.png)

### 4.4 Menjalankan Pembaca Torrent dengan Argumen

Agar file yang dianalisis dapat dipilih saat program dijalankan, skrip `read_torrent.py` menggunakan `argparse` dan menerima satu argumen posisi `path_file_torrent`. Bentuk pemanggilannya:

```powershell
python read_torrent.py FreeBSD-15.0-RELEASE-amd64-bootonly.iso.torrent
```

Argumen tersebut kemudian diteruskan ke fungsi `baca_metadata_torrent()`, sehingga file tidak lagi ditentukan secara tetap di dalam program. Screenshot memperlihatkan pemanggilan dengan nama file torrent sebagai argumen dan keluaran metadata untuk file tersebut. Karena nama file yang dipakai sama dengan file pada pengujian sebelumnya, isi keluarannya juga sama. Setelah skrip diperbarui, pemanggilan yang sama diuji kembali untuk memastikan argumen diterima.

![Uji pembacaan metadata dengan argumen nama file](images/4-uji%20python%20read_torrent.py%20FreeBSD-15.0-RELEASE-amd64-bootonly.iso.torrent.png)

## 5. Hasil Praktikum

| No. | Praktikum            | Hasil                                                                                                                                            |
| --- | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Chat P2P             | Dua proses berhasil terhubung melalui `localhost` pada port 5001 dan 5002 serta saling menerima pesan.                                           |
| 2   | Simulasi DHT         | Tiga node berhasil diurutkan; data diarahkan ke node berdasarkan key, dua pencarian berhasil, dan satu pencarian data yang belum disimpan gagal. |
| 3   | Metadata torrent     | Program menampilkan tracker, nama torrent, ukuran file dan piece, info hash, serta jumlah pieces.                                                |
| 4   | Argumen file torrent | `read_torrent.py` diperbarui agar menerima path file sebagai argumen posisi, bukan hanya memakai nama file tetap.                                |

## 6. Analisis

Praktikum chat menunjukkan bahwa komunikasi P2P dapat dilakukan tanpa server pusat yang menjadi perantara pesan. Dalam demonstrasi, kedua proses berjalan pada satu komputer dengan alamat `localhost`, tetapi masing-masing membuka port server dan menghubungi port peer. Untuk komunikasi dari komputer berbeda, alamat tujuan perlu diganti dengan IP peer yang dapat dijangkau dan koneksi port harus diizinkan oleh konfigurasi jaringan.

Simulasi DHT menunjukkan alur pemetaan key data ke node berdasarkan urutan ID dalam ring. Node yang dipilih adalah successor, yaitu node pertama yang ID-nya tidak lebih kecil daripada key; pencarian berputar kembali ke node pertama jika key lebih besar daripada seluruh ID. Hasil ini memperlihatkan bagaimana kunci membantu menentukan lokasi pencarian tanpa memeriksa semua node satu per satu. Namun, program ini masih simulasi dalam satu proses: daftar node dan penyimpanan berada dalam memori yang sama, sehingga belum melakukan routing jaringan antarmesin. Hash 8-bit juga memiliki ruang ID kecil dan berpotensi mengalami tabrakan.

Pada bagian torrent, metadata menunjukkan bagaimana file dibagi menjadi potongan-potongan (pieces) yang diidentifikasi melalui hash. Info hash membantu mengidentifikasi metadata torrent, sedangkan kumpulan hash pieces dapat digunakan client torrent untuk memeriksa potongan data. Program hanya menganalisis file `.torrent` dan tidak menghubungi tracker atau mengunduh potongan file.

Perubahan pada `read_torrent.py` memisahkan nama file masukan dari isi program. Dengan argumen posisi, file berbeda dapat dianalisis tanpa mengedit kode; `argparse` juga menyediakan pesan penggunaan jika argumen tidak diberikan.

## 7. Kendala dan Solusi

| Kendala atau hal yang perlu diperhatikan                                             | Solusi atau pemahaman                                                                                |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| Program chat perlu dijalankan pada dua terminal agar ada peer yang menerima koneksi. | Jalankan kedua proses dengan port berbeda dan atur masing-masing agar menghubungi port peer lainnya. |
| `localhost` hanya menunjuk komputer yang sama.                                       | Untuk komunikasi lintas komputer, gunakan alamat IP peer yang benar dan pastikan port dapat diakses. |
| Pencarian `praktikum.py` menghasilkan data tidak ditemukan.                          | File tersebut memang tidak disimpan dalam simulasi; status gagal merupakan hasil yang diharapkan.    |
| Program pembaca torrent sebelumnya menetapkan nama file secara tetap.                | Tambahkan argumen posisi menggunakan `argparse`, lalu teruskan nilainya ke fungsi pembaca metadata.  |
| Potongan `pieces` berisi byte hash, bukan teks biasa.                                | Hitung jumlah pieces dengan membagi panjang data tersebut dengan 20 byte per hash.                   |

## 8. Kesimpulan

Praktikum Modul 12 memperlihatkan tiga contoh penerapan teknologi P2P. Socket TCP memungkinkan dua proses berperan sebagai server dan client untuk bertukar pesan langsung. DHT mengarahkan data ke node berdasarkan hash key dan urutan node dalam ring. File torrent menyimpan metadata yang dapat dibaca untuk mengetahui tracker, identitas konten, ukuran piece, serta jumlah pieces.

Berdasarkan hasil yang tersedia, chat berhasil bertukar pesan, pencarian data pada simulasi DHT berhasil untuk data yang telah disimpan dan gagal untuk data yang belum ada, serta metadata torrent berhasil ditampilkan. Program pembaca torrent juga telah disesuaikan agar menerima nama file sebagai argumen sehingga dapat digunakan untuk file `.torrent` yang berbeda.

## 9. Referensi

1. Materi Praktikum Sistem Terdistribusi dan Terdesentralisasi, Modul 12: Teknologi P2P.
2. Dokumentasi Python, [socket](https://docs.python.org/3/library/socket.html) dan [argparse](https://docs.python.org/3/library/argparse.html).
3. Dokumentasi package [bcoding](https://pypi.org/project/bcoding/).
