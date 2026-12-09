# Laporan Praktikum Sistem Terdistribusi dan Terdesentralisasi

## Pertemuan 10: Data Terdistribusi

### Identitas

- Nama: **Diana Amelia**
- NIM: **255410042**
- Kelas: **Informatika-1**

## 1. Tujuan

1. Memasang dan menjalankan YugabyteDB pada lingkungan Ubuntu.
2. Membentuk cluster YugabyteDB yang terdiri dari tiga node.
3. Mengatur penempatan data dan memahami toleransi kegagalan cluster.
4. Membuat tabel dengan primary key berpartisi range dan hash.
5. Mengamati distribusi tablet serta membandingkan query plan untuk pemindaian seluruh tabel, pencarian satu baris, dan pencarian rentang.

## 2. Dasar Teori

### 2.1 Basis Data Terdistribusi

Basis data terdistribusi menyimpan dan memproses data pada beberapa node yang saling terhubung. Penggunaan banyak node memungkinkan data dan beban kerja tersebar, serta mendukung ketersediaan layanan ketika terjadi gangguan pada sebagian infrastruktur. YugabyteDB menyediakan basis data terdistribusi dengan antarmuka yang kompatibel dengan PostgreSQL melalui YSQL.

### 2.2 Cluster, Node, dan Replikasi

Cluster adalah kumpulan node yang bekerja sebagai satu sistem. Node menyimpan bagian data dalam tablet dan berkomunikasi dengan node lain untuk melayani permintaan. Replication factor (RF) menunjukkan jumlah salinan data yang dipertahankan. Penempatan replika pada zona berbeda dapat membantu cluster bertahan ketika suatu zona mengalami gangguan.

### 2.3 Tablet dan Partisi

Tablet adalah unit pembagian data yang dikelola dan didistribusikan oleh YugabyteDB. Pada partisi **range**, baris dikelompokkan menurut rentang nilai kunci, sehingga kondisi pencarian rentang dapat diarahkan ke bagian data yang relevan. Pada partisi **hash**, nilai kunci di-hash untuk menyebarkan baris ke tablet; urutan hasil tidak mencerminkan urutan nilai kunci.

### 2.4 Query Plan

`EXPLAIN` memperlihatkan strategi yang dipilih database untuk menjalankan query. **Seq Scan** membaca baris tabel secara berurutan, sedangkan **Index Scan** menggunakan indeks untuk menemukan baris yang sesuai. Hasil `EXPLAIN ANALYZE` pada praktikum ini juga memperlihatkan waktu eksekusi dan jumlah baris yang dibaca. Angka tersebut merupakan hasil pengamatan pada data dan lingkungan praktikum, bukan tolok ukur kinerja umum.

## 3. Alat dan Bahan

- Komputer dengan Ubuntu pada WSL.
- YugabyteDB versi `2025.2.9.0` untuk Linux x86_64.
- Terminal Ubuntu dan YSQL shell.
- Browser untuk membuka YugabyteDB Web UI.
- Data contoh dengan enam baris untuk masing-masing tabel.

## 4. Langkah Pengerjaan

### 4.1 Mengunduh dan Menyiapkan YugabyteDB

Arsip YugabyteDB diunduh dari situs resmi, diekstrak ke direktori kerja, lalu tautan simbolik `yugabytedb` dibuat agar direktori versi dapat diakses melalui nama yang tetap. Perintah terakhir pada screenshot berpindah ke direktori tersebut. Output unduhan menunjukkan berkas berhasil disimpan seluruhnya.

![Unduh dan ekstrak YugabyteDB](images/1-Instalasi_YugabyteDB.png)

### 4.2 Menjalankan Pemeriksaan Pasca-Instalasi

Skrip `post_install.sh` dijalankan untuk memeriksa komponen yang disertakan. Hasil pengujian modul OpenSSL/FIPS yang terlihat berstatus `Pass`, dan skrip berakhir dengan `INSTALL PASSED`. Ini menunjukkan pemeriksaan pasca-instalasi pada screenshot selesai dengan sukses.

![Pemeriksaan pasca-instalasi](images/2-Post_Install.png)

### 4.3 Menambahkan YugabyteDB ke PATH

Direktori `bin`, `postgres/bin`, dan `tools` ditambahkan ke variabel `PATH` melalui konfigurasi `~/.bashrc`. Perintah `source ~/.bashrc` memuat ulang konfigurasi untuk sesi terminal saat itu, sehingga perintah YugabyteDB dapat dipanggil tanpa menuliskan lokasi lengkapnya.

![Konfigurasi PATH](images/3-Konfigurasi_PATH.png)

### 4.4 Memeriksa Locale Ubuntu

Perintah `locale -a` menampilkan locale yang tersedia, termasuk `C`, `C.utf8`, `POSIX`, dan `en_US.utf8`. Pemeriksaan ini menjadi bukti konfigurasi locale pada lingkungan Ubuntu sebelum cluster dijalankan.

![Pemeriksaan locale Ubuntu](images/4-Locale_Ubuntu.png)

### 4.5 Menjalankan Node Pertama

Perintah `yugabyted status` digunakan untuk memeriksa node pertama pada direktori data `~/var/node1`. Output memperlihatkan status `Running`, status YSQL `Ready`, dan replication factor sementara `1`. Node ini menjadi node awal yang kemudian digunakan sebagai alamat untuk menggabungkan node lain.

![Status node pertama](images/5-Node1_Running.png)

### 4.6 Menggabungkan Node Kedua

Node kedua dijalankan dengan alamat iklan `127.0.0.2`, direktori data tersendiri, dan lokasi zona `us-east-2b`. Argumen `--join 127.0.0.1` mengarahkannya ke node pertama. Output mengonfirmasi node berhasil bergabung dengan cluster, UI siap, dan pemeriksaan data placement berhasil. Status node menunjukkan layanan berjalan dan YSQL siap.

![Node kedua bergabung](images/6-Node2_Joined.png)

### 4.7 Menggabungkan Node Ketiga

Node ketiga dijalankan dengan alamat `127.0.0.3` dan zona `us-east-2c`, kemudian bergabung melalui node pertama. Output menunjukkan proses bergabung berhasil dan replication factor cluster menjadi `3`. Pesan peringatan tentang transparent hugepages dan mode tanpa autentikasi/enkripsi juga terlihat; konfigurasi tersebut sesuai untuk praktikum lokal, bukan lingkungan produksi yang terbuka.

![Node ketiga bergabung](images/7-Node3_Joined.png)

### 4.8 Mengatur Data Placement dan Memeriksa Cluster

Konfigurasi data placement menggunakan toleransi kegagalan berdasarkan zona. Perintah berhasil dengan keterangan bahwa primary cluster dapat bertahan dari kegagalan paling banyak satu availability zone. Web UI kemudian digunakan untuk memeriksa kesehatan node dan ringkasan cluster.

Screenshot daftar node memperlihatkan tiga node sehat pada zona `us-east-2a`, `us-east-2b`, dan `us-east-2c`, dengan masing-masing total 13 tablet. Screenshot overview menampilkan tiga node berjalan, replication factor `3`, 13 tablet, serta fault tolerance pada tingkat availability zone. UI juga mencatat peringatan transparent hugepages dinonaktifkan dan enkripsi/autentikasi belum diaktifkan.

![Konfigurasi toleransi kegagalan zona](images/8-Data_Placement.png)

![Daftar tiga node pada Web UI](images/9-YugabyteDB_Web_UI.png)

![Ringkasan cluster pada Web UI](images/10-YugabyteDB_Web_UI.png)

### 4.9 Membuat dan Mengisi Tabel dengan Primary Key Range

Tabel `user_range` dibuat dengan kolom `id` dan `name`, serta primary key `id ASC`. Enam baris kemudian dimasukkan dan diperiksa menggunakan `SELECT *`. Hasil query menampilkan seluruh enam baris dengan nilai `id` berurutan dari 1 hingga 6.

![Membuat tabel user_range](images/11-Range_Create_Table.png)

![Memasukkan dan menampilkan data user_range](images/12-Range_Insert_Data.png)

### 4.10 Mengamati Query Plan pada Tabel Range

Query untuk membaca seluruh tabel menghasilkan **Seq Scan** dan membaca enam baris. Query pencarian `id = 1` menggunakan **Index Scan** pada primary key dan membaca satu baris. Query rentang `id > 2 AND id < 6` juga menggunakan **Index Scan** dengan kondisi tersebut dan membaca tiga baris. Hasil ini memperlihatkan bahwa indeks primary key range dapat digunakan pada pencarian titik maupun rentang dalam contoh praktikum.

![Query plan pemindaian seluruh user_range](images/13-Range_Explain_All.png)

![Query plan pencarian satu ID pada user_range](images/14-Range_Explain_Point.png)

![Query plan pencarian rentang pada user_range](images/15-Range_Explain_Range.png)

### 4.11 Membuat Partisi Range dengan Split Eksplisit

Tabel `users` dibuat dengan primary key `user_id ASC` dan split eksplisit pada nilai 3, 6, dan 9. Enam baris dimasukkan dan seluruhnya berhasil ditampilkan. Pemeriksaan `yb_table_properties` memperlihatkan empat tablet dan nol kolom hash key, konsisten dengan penggunaan pembagian berdasarkan rentang pada tabel ini.

![Membuat tabel range dengan split dan memeriksa tablet](images/16-Range_Split_Table.png)

![Informasi tablet pada tabel range](images/17-Range_Tablets.png)

### 4.12 Membuat dan Mengisi Tabel dengan Primary Key Hash

Tabel `user_hash` dibuat dengan `id` sebagai primary key berjenis hash. Setelah enam baris dimasukkan, `SELECT *` mengembalikan seluruh data, tetapi urutannya tidak berurutan menurut `id`. Pemeriksaan tersebut menunjukkan bahwa hasil query tanpa `ORDER BY` tidak menjamin urutan berdasarkan nilai kunci.

![Membuat tabel user_hash](images/18-Hash_Create_Table.png)

![Memasukkan dan menampilkan data user_hash](images/19-Hash_Insert_Data.png)

### 4.13 Mengamati Query Plan pada Tabel Hash

Pemindaian seluruh tabel `user_hash` menghasilkan **Seq Scan** dan membaca enam baris. Pencarian `id = 1` menggunakan **Index Scan** pada primary key hash dan membaca satu baris. Namun, query rentang `id > 2 AND id < 6` menghasilkan **Seq Scan** dengan filter, membaca enam baris untuk memperoleh tiga baris yang memenuhi kondisi. Pengamatan ini menunjukkan perbedaan rencana untuk pencarian titik dan rentang pada contoh yang diuji.

![Query plan pemindaian seluruh user_hash](images/20-Hash_Explain_All.png)

![Query plan pencarian satu ID pada user_hash](images/21-Hash_Explain_Point.png)

![Query plan pencarian rentang pada user_hash](images/22-Hash_Explain_Range.png)

### 4.14 Menghentikan Node

Setelah pengujian selesai, sesi YSQL ditutup dan perintah `yugabyted stop` dijalankan untuk node ketiga, kedua, lalu pertama menggunakan direktori data masing-masing. Terminal mengonfirmasi setiap node berhenti. Langkah ini menutup proses cluster praktikum secara berurutan.

![Menghentikan node ketiga, kedua, dan pertama](images/23-Stop%20Node1%2C%20Node2%2C%20Node3.png)

## 5. Hasil Praktikum

| No. | Pengujian                | Hasil yang Terlihat                                                                                                                       |
| --- | ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Persiapan instalasi      | Skrip pasca-instalasi berakhir dengan `INSTALL PASSED`; PATH dan locale Ubuntu diperiksa.                                                 |
| 2   | Pembentukan cluster      | Tiga node berhasil berjalan dan bergabung; Web UI melaporkan tiga node sehat dan RF `3`.                                                  |
| 3   | Data placement           | Konfigurasi berhasil dan menyatakan cluster dapat bertahan dari kegagalan paling banyak satu availability zone.                           |
| 4   | Tabel range `user_range` | Enam baris berhasil dimasukkan; pencarian titik dan rentang menggunakan Index Scan, sedangkan pembacaan semua baris menggunakan Seq Scan. |
| 5   | Split tabel `users`      | Tiga nilai split eksplisit menghasilkan empat tablet; pemeriksaan menunjukkan nol hash key columns.                                       |
| 6   | Tabel hash `user_hash`   | Enam baris berhasil dimasukkan; urutan hasil tanpa `ORDER BY` tidak berurutan menurut `id`.                                               |
| 7   | Query plan hash          | Pencarian titik menggunakan Index Scan, sedangkan pencarian rentang menggunakan Seq Scan dan memeriksa enam baris.                        |
| 8   | Penghentian cluster      | Ketiga node berhasil dihentikan menggunakan `yugabyted stop`.                                                                             |

# TUGAS PRAKTIKUM

### 1. Introduction to Distributed SQL (Practitioner - Skills)

Modul pertama ini membahas konsep fundamental mengenai evolusi basis data menuju arsitektur _cloud-native_ dan _distributed SQL_[cite: 3].

- **Latar Belakang & Masalah Skala:** Memahami keterbatasan basis data RDBMS monolitik tradisional dalam menangani skalabilitas horizontal serta kelemahan basis data NoSQL yang mengorbankan konsistensi data demi ketersediaan.
- **Konsep Distributed SQL:** Mengenal karakteristik utama _distributed SQL_, seperti dukungan penuh terhadap transaksi ACID terdistribusi, konsistensi kuat (_strong consistency_), serta kemampuan _horizontal scaling_ secara otomatis.
- **Teorema CAP & Konsensus:** Memahami bagaimana sistem terdistribusi menyeimbangkan _Consistency_ dan _Availability_ saat terjadi _Partition_ (CP dalam teorema CAP) menggunakan protokol konsensus terdistribusi seperti Raft.

![Lencana Introduction to Distributed SQL - Practitioner Skills](images/Introduction%20to%20Distributed%20SQL.png)

_Lencana ini menjadi bukti penyelesaian modul. Sebagai mahasiswa, saya belajar bagaimana konsistensi dan ketersediaan data dijaga ketika sistem terdistribusi menghadapi gangguan jaringan._

### 2. Introduction to YugabyteDB (Practitioner - Skills)

Modul kedua berfokus pada pengenalan arsitektur internal, komponen utama, dan cara kerja YugabyteDB sebagai sistem manajemen basis data terdistribusi[cite: 2].

- **Arsitektur Berlapis (_Layered Architecture_):**
  - **Yugabyte Query Layer (YQL):** Lapisan atas yang menangani pemrosesan _query_ dan kompatibilitas API, meliputi **YSQL** (kompatibel dengan PostgreSQL) dan **YCQL** (berbasis Apache Cassandra).
  - **DocDB (Distributed Document Store):** Lapisan penyimpanan bawah yang mengelola _sharding_ (pemecahan data menjadi _tablet_), replikasi data berbasis Raft, serta transaksi terdistribusi.
- **Komponen Cluster (`yb-master` & `yb-tserver`):** Memahami peran `yb-master` sebagai pengelola metadata sistem dan penyeimbang beban (_load balancer_), serta `yb-tserver` yang bertugas menyimpan data aktual dan melayani permintaan _input/output_ dari klien.
- **High Availability & Fault Tolerance:** Cara YugabyteDB mempertahankan ketersediaan layanan dan mencegah kehilangan data secara otomatis ketika terjadi kegagalan pada _node_ atau zona ketersediaan (_availability zone_).

![Lencana Introduction to YugabyteDB - Practitioner Skills](images/Introduction%20to%20YugabyteDB.png)

_Lencana ini menandai penyelesaian materi arsitektur YugabyteDB. Saya memahami pembagian peran antara lapisan kueri, penyimpanan, dan komponen cluster dalam mengelola data terdistribusi._

### 3. Basics of Distributed SQL Exam (Practitioner - Exam)

Tahap evaluasi akhir untuk memvalidasi pemahaman teoretis dan praktis dari keseluruhan materi _learning path_[cite: 1].

- **Cakupan Evaluasi:** Menguji pemahaman menyeluruh terkait prinsip dasar _distributed SQL_, mekanisme replikasi dan _sharding_ pada DocDB, perbedaan penggunaan YSQL dan YCQL, serta penerapan arsitektur _high availability_ pada YugabyteDB.
- **Hasil:** Berhasil menyelesaikan ujian sertifikasi tingkat _Practitioner_ sebagai bukti penguasaan dasar-dasar sistem basis data terdistribusi menggunakan YugabyteDB[cite: 1].

![Lencana Basics of Distributed SQL - Practitioner Exam](images/Basics%20of%20Distributed%20SQL%20Exam.png)

_Lencana ujian ini menjadi bukti evaluasi akhir. Proses belajar dan ujian membantu saya menghubungkan konsep sistem terdistribusi dengan penerapannya pada basis data._

## 6. Analisis

Praktikum menunjukkan tahapan dasar menjalankan database terdistribusi: menyiapkan perangkat lunak, menjalankan node awal, menggabungkan node tambahan, lalu memeriksa status dan penempatan data melalui Web UI. Ketiga node berada pada zona berbeda dan UI melaporkan semuanya sehat. Konfigurasi data placement menyatakan toleransi terhadap kegagalan satu zona; ini merupakan hasil konfigurasi yang terlihat, bukan uji pemadaman zona secara langsung.

Pada tabel `user_range`, primary key menggunakan urutan ascending. Hasil query plan menunjukkan Index Scan untuk pencarian satu nilai maupun rentang nilai, sedangkan query tanpa kondisi membaca seluruh tabel melalui Seq Scan. Tabel `users` yang dibuat dengan tiga split eksplisit tercatat memiliki empat tablet, memperlihatkan bahwa pemisahan rentang dapat dikonfigurasi untuk membagi ruang kunci ke beberapa tablet.

Pada tabel `user_hash`, pencarian berdasarkan satu nilai tetap menggunakan Index Scan. Sebaliknya, query rentang menggunakan Seq Scan dan menerapkan filter setelah membaca baris. Karena nilai primary key hash disebarkan berdasarkan hasil hash, urutan kunci tidak menyediakan rentang berurutan yang sama seperti partisi range. Perbedaan hasil enam baris `user_hash` yang tampil tidak urut juga menegaskan bahwa urutan keluaran tidak boleh diasumsikan tanpa klausa `ORDER BY`.

Jumlah data dalam pengujian hanya enam baris, sehingga kesimpulan yang tepat terbatas pada strategi query plan dan baris yang dipindai dalam percobaan ini. Waktu eksekusi yang tercantum pada screenshot tidak cukup untuk menyimpulkan bahwa satu strategi selalu lebih cepat pada beban nyata.

## 7. Kendala dan Solusi

| Kendala atau Catatan                                                                                  | Penanganan                                                                                                                                  |
| ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Node tambahan perlu diarahkan ke cluster yang sudah berjalan.                                         | Menggunakan alamat node pertama pada opsi `--join` dan memeriksa pesan bahwa node berhasil bergabung.                                       |
| Startup menampilkan peringatan transparent hugepages serta autentikasi dan enkripsi yang belum aktif. | Mencatat peringatan tersebut dan membatasi konfigurasi tanpa keamanan ini untuk praktikum lokal; jangan membuka cluster ke trafik internet. |
| Hasil `SELECT` pada tabel hash tidak tampil berurutan menurut primary key.                            | Tidak mengasumsikan urutan alami hasil query; gunakan `ORDER BY` jika urutan tertentu dibutuhkan.                                           |
| Query rentang pada tabel hash memakai Seq Scan pada percobaan.                                        | Membandingkan query plan dengan tabel range dan memahami bahwa pemilihan partisi sebaiknya disesuaikan dengan pola query.                   |
| Waktu query pada dataset kecil berubah sesuai kondisi lingkungan.                                     | Menggunakan jenis scan dan jumlah baris yang dipindai untuk analisis, bukan menjadikan angka waktu sampel sebagai tolok ukur umum.          |

## 8. Kesimpulan

Praktikum berhasil menyiapkan YugabyteDB pada Ubuntu dan membentuk cluster tiga node dengan replication factor `3`. Web UI menunjukkan semua node sehat, sedangkan pengaturan data placement menyatakan toleransi terhadap kegagalan satu availability zone. Setelah pengujian, ketiga node berhasil dihentikan.

Eksperimen tabel memperlihatkan perbedaan pola query plan antara primary key range dan hash pada data contoh. Pencarian titik menggunakan Index Scan pada keduanya, tetapi query rentang pada tabel range menggunakan Index Scan sementara pada tabel hash menggunakan Seq Scan. Praktikum juga menunjukkan bahwa pemilihan strategi partisi perlu mengikuti bentuk query yang umum digunakan serta bahwa hasil query tanpa `ORDER BY` tidak menjamin urutan baris tertentu.

## 9. Referensi

1. [YugabyteDB Documentation](https://docs.yugabyte.com/).
2. [YugabyteDB Architecture](https://docs.yugabyte.com/stable/architecture/).
3. [PostgreSQL Documentation: EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html).
