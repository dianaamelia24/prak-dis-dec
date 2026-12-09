# Laporan Praktikum Sistem Terdistribusi dan Terdesentralisasi

## Pertemuan 09: Arsitektur Microservices - GraphQL dan gRPC

### Identitas

- Nama: **Diana Amelia**
- NIM: **255410042**
- Kelas: **Informatika-1**

## 1. Tujuan

1. Memahami peran GraphQL dan gRPC sebagai mekanisme komunikasi pada sistem terdistribusi.
2. Membuat endpoint GraphQL yang membaca seluruh data tabel SQLite.
3. Membuat client GraphQL untuk meminta dan menampilkan data dari server.
4. Mendefinisikan kontrak layanan gRPC menggunakan Protocol Buffers.
5. Mengompilasi file `.proto`, menjalankan server gRPC, dan mengambil satu data berdasarkan ID.
6. Menjelaskan hasil setiap tahap berdasarkan bukti praktikum.

## 2. Dasar Teori

### 2.1 Arsitektur Microservices

Microservices membagi aplikasi menjadi layanan-layanan yang berkomunikasi melalui antarmuka yang disepakati. Client, termasuk antarmuka pengguna atau program lain, meminta layanan kepada backend melalui jaringan. Dalam praktikum ini, GraphQL dan gRPC digunakan sebagai dua pendekatan komunikasi client-server.

### 2.2 GraphQL

GraphQL adalah bahasa query untuk meminta data dari API. Client menyebutkan field yang dibutuhkan, sedangkan server menyelesaikan query tersebut dan mengembalikan hasilnya. Dengan Strawberry, schema dan resolver GraphQL dibuat di Python. Endpoint pada praktikum ini tersedia di `http://localhost:8000/graphql`, dan dapat diuji melalui GraphiQL di browser maupun program client.

### 2.3 gRPC dan Protocol Buffers

gRPC menyediakan komunikasi remote procedure call antara client dan server. Bentuk request, response, serta nama prosedur didefinisikan di file `.proto`. File tersebut dikompilasi menjadi modul Python yang berisi message Protocol Buffers dan stub gRPC. Client dan server harus memakai definisi serta hasil kompilasi yang kompatibel agar dapat berkomunikasi.

### 2.4 Database Praktikum

Database yang digunakan adalah `08/departemen-sdm.db` dari pertemuan sebelumnya. Untuk tugas pertemuan ini, tabel yang digunakan adalah `aset_server`, dengan satu primary key dan kolom bertipe `INT`, `CHAR`, `VARCHAR`, `BOOLEAN`, dan `FLOAT`.

| Kolom            | Tipe data     | Keterangan                |
| ---------------- | ------------- | ------------------------- |
| `id`             | `INTEGER`     | Primary key               |
| `jumlah_core`    | `INT`         | Jumlah core server        |
| `kode_rak`       | `CHAR(5)`     | Kode rak                  |
| `nama_server`    | `VARCHAR(50)` | Nama server               |
| `aktif`          | `BOOLEAN`     | Status aktif              |
| `penggunaan_cpu` | `FLOAT`       | Persentase penggunaan CPU |

Tabel `aset_server` berisi lima baris. GraphQL mengembalikan seluruh baris, sedangkan client gRPC pada tugas ini meminta baris dengan `id = 2`.

## 3. Alat dan Bahan

- Komputer dengan Python dan `uv`.
- Paket Python yang tercantum pada `requirements.txt` di direktori server dan client terkait.
- Strawberry GraphQL dan FastAPI untuk server GraphQL.
- Pustaka `gql` sebagai salah satu contoh client GraphQL; client tugas juga menggunakan modul bawaan Python `urllib`.
- `grpcio` dan `grpcio-tools` untuk komunikasi gRPC dan kompilasi Protocol Buffers.
- Database SQLite `08/departemen-sdm.db`.
- Browser untuk mengakses GraphiQL.
- Source code dan bukti praktikum pada direktori `09/src/` dan `09/images/`.

Lingkungan virtual dibuat dan paket dipasang pada direktori masing-masing server/client sesuai kebutuhan. Contoh perintah untuk menyiapkan lingkungan GraphQL server di PowerShell:

```powershell
cd .\src\graphql\server
uv venv
uv pip install -r requirements.txt
.\.venv\Scripts\Activate.ps1
```

Sebelum mengaktifkan lingkungan virtual lain, lingkungan yang sedang aktif dinonaktifkan terlebih dahulu dengan `deactivate`.

## 4. Langkah Pengerjaan

### 4.1 Menyiapkan Direktori dan Dependensi

Direktori `src/graphql` dan `src/grpc` masing-masing memisahkan source code server dan client. Dependensi dipasang dari file `requirements.txt` di direktori yang bersangkutan agar paket server dan client dapat dikelola secara terpisah.

Screenshot berikut memperlihatkan susunan direktori GraphQL dan gRPC beserta file konfigurasi dan dependensinya. Gambar ini merupakan bukti penyiapan struktur proyek, bukan hasil query.

![Struktur direktori dan requirements](images/0-Struktur%20Instalasi%20requirements%20GraphQL%20server%20dan%20clien.png)

### 4.2 Meninjau Contoh GraphQL dari Materi

Sebagai pengenalan, materi menyediakan contoh server GraphQL berbasis Strawberry dan tabel `sdm`. Screenshot pertama menunjukkan pemeriksaan paket Strawberry dan server contoh yang berjalan pada port 8000. Screenshot browser berikutnya menunjukkan GraphiQL dapat diakses melalui `localhost:8000/graphql`.

Kedua screenshot ini adalah demonstrasi awal dari materi. Tampilan GraphiQL yang masih berisi query sambutan hanya menunjukkan halaman dapat dibuka; tampilan tersebut belum membuktikan query tugas `aset_server` berhasil.

![Menjalankan Strawberry pada contoh materi](images/1-menjalankan%20strawbery.png)

![Membuka GraphiQL pada browser](images/2-menjalankan%20localhost%208000%20strawbery.png)

Screenshot berikutnya memperlihatkan query terhadap tabel `sdm` dan hasil tiga data karyawan. Ini juga merupakan contoh materi, bukan output tabel yang digunakan pada tugas utama.

![Output query GraphQL contoh tabel sdm](images/3-output%20strawbery.png)

Client `gql` pada contoh materi kemudian dijalankan dan mencetak tiga record `sdm`. Hasil ini membuktikan pola pemanggilan endpoint oleh client, sedangkan hasil client tugas `aset_server` ditunjukkan pada subbab 4.5.

![Menjalankan client GraphQL contoh materi](images/4-menjalankan%20graphql%20client.png)

### 4.3 Memeriksa Database Tugas

Database diperiksa untuk memastikan struktur tabel dan data yang akan disajikan melalui layanan. Screenshot schema menampilkan kolom `id` sebagai primary key serta kolom `jumlah_core`, `kode_rak`, `nama_server`, `aktif`, dan `penggunaan_cpu`.

![Schema database tugas](images/9-struktur_database-TUGAS.png)

Isi tabel memperlihatkan lima aset server. Contohnya, baris dengan ID 2 memiliki 8 core, berada di rak `RK-01`, bernama `srv-db-01`, berstatus aktif, dan memiliki penggunaan CPU 54.2.

![Data tabel aset_server](images/10-Data%20Tabel%20aset_server.png)

### 4.4 Membuat dan Menjalankan GraphQL untuk `aset_server`

Server GraphQL tugas didefinisikan pada `src/graphql/server/main.py`. Tipe `AsetServer` memetakan enam kolom dari tabel. Resolver `semua_server` membaca seluruh data dengan urutan berdasarkan ID, lalu mengubah nilai `aktif` menjadi Boolean sebelum mengembalikan hasil. Aplikasi FastAPI mendaftarkan GraphQL Router pada prefix `/graphql`.

Screenshot kode memperlihatkan konfigurasi path database ke file pada folder `08`, pemetaan tipe data, pembacaan SQLite, dan definisi resolver. Untuk menjalankan aplikasi dari direktori server, server ASGI dapat dijalankan dengan:

```powershell
uv run uvicorn main:app --reload
```

![Kode server GraphQL aset_server](images/11-Kode%20GraphQL%20Server.png)

Query berikut meminta semua field untuk seluruh aset:

```graphql
query {
  semuaServer {
    id
    jumlahCore
    kodeRak
    namaServer
    aktif
    penggunaanCpu
  }
}
```

Nama field pada query GraphQL menggunakan camelCase, misalnya `jumlahCore` dan `penggunaanCpu`. Screenshot endpoint menampilkan query tersebut dan lima objek pada response. Nilai status aktif tampil sebagai Boolean (`true` atau `false`), sedangkan penggunaan CPU tampil sebagai bilangan desimal.

![Query dan hasil endpoint GraphQL](images/12-GraphQL%20Endpoint.png)

### 4.5 Mengakses GraphQL dengan Client

Client tugas pada `src/graphql/client/client.py` mengirimkan query sebagai HTTP POST ke `http://127.0.0.1:8000/graphql`. Payload JSON berisi query GraphQL, kemudian response dibaca dan dicetak dalam format JSON.

![Kode client GraphQL untuk aset_server](images/13-Kode%20GraphQL%20Client.png)

Setelah server berjalan, client dieksekusi. Output memperlihatkan response dengan lima record, yaitu data ID 1 sampai 5. Hasil ini memenuhi tugas GraphQL untuk mengambil semua data dari tabel.

![Hasil client GraphQL](images/14-Hasil%20GraphQL%20Client.png)

### 4.6 Mendefinisikan dan Mengompilasi Layanan gRPC

Materi juga menyertakan demonstrasi dasar gRPC menggunakan layanan `SdmService`. Screenshot berikut memperlihatkan proses kompilasi proto contoh dari direktori server dan terbentuknya dua file Python hasil generate. Keduanya mendokumentasikan alur kompilasi, tetapi merupakan contoh materi yang berbeda dari kontrak tugas `AsetServerService` pada bagian berikutnya.

![Kompilasi proto contoh materi](images/5-Kompilasi%20file%20proto%20pada%20server.png)

![Dua file hasil kompilasi contoh materi](images/6-menghasilkan%202%20file%20proto.png)

Screenshot selanjutnya menunjukkan server contoh berhasil dijalankan pada port 50051. Client contoh mengirim request untuk data karyawan dan menunjukkan status `NOT_FOUND` untuk data yang tidak tersedia. Kedua bukti ini menjelaskan pola request-response dan penanganan ID yang tidak ditemukan pada contoh `SdmService`, bukan hasil request tugas `aset_server`.

![Server contoh gRPC berjalan](images/7-Jalankan%20gRPC%20server.png)

![Output client contoh gRPC](images/8-Jalankan%20gRPC%20client.png)

Kontrak gRPC tugas didefinisikan pada `src/grpc/service.proto`. Message `AsetServer` memuat seluruh field tabel, `ServerRequest` membawa ID yang diminta, dan `ServerResponse` mengembalikan satu message server. Service `AsetServerService` menyediakan prosedur `GetServerById`.

![Definisi service.proto untuk aset_server](images/15-gRPC_Service_Proto.png)

Karena tugas meminta satu data berdasarkan ID, response tidak menggunakan `repeated`. Jika response dirancang untuk mengembalikan banyak data, skema perlu diubah agar memuat daftar message berulang.

File `.proto` dikompilasi dari root folder `09` dengan `grpc_tools.protoc`. Perintah pada screenshot menghasilkan `service_pb2.py` dan `service_pb2_grpc.py` pada direktori `src/grpc`, yang kemudian digunakan oleh server dan client:

```bash
python -m grpc_tools.protoc \
  -I ./src/grpc \
  --python_out=./src/grpc \
  --grpc_python_out=./src/grpc \
  ./src/grpc/service.proto
```

Screenshot kompilasi memperlihatkan dua file Python hasil generate berada di `src/grpc`. Untuk source tugas, file hasil generate pada direktori ini yang digunakan; salinan `service.proto` dan file hasil generate yang berada di subdirektori `src/grpc/server` atau `src/grpc/client` masih memuat contoh lama `SdmService`.

![Hasil kompilasi Protocol Buffers](images/16-gRPC%20Hasil%20Kompilasi.png)

### 4.7 Menjalankan Server dan Client gRPC

Server gRPC pada `src/grpc/server/server.py` membuka database, mencari baris berdasarkan ID, lalu membentuk `ServerResponse`. Jika ID tidak ditemukan, server mengembalikan status `NOT_FOUND`. Server mendengarkan pada port `50051`.

![Kode server gRPC aset_server](images/17-gRPC%20Server%20Code.png)

Screenshot terminal menunjukkan server berhasil berjalan dan mendengarkan pada port 50051.

![Server gRPC berjalan](images/18-gRPC%20Server%20Running.png)

Client pada `src/grpc/client/client.py` terhubung ke `localhost:50051`, membuat request dengan ID 2, lalu memanggil `GetServerById`. Program mencetak field-field server dari response.

![Kode client gRPC](images/19-gRPC%20Client%20Code.png)

Output client menampilkan data server ID 2: 8 core, kode rak `RK-01`, nama `srv-db-01`, status aktif `True`, dan penggunaan CPU sekitar 54.2. Tampilan nilai `54.20000076293945` merupakan representasi desimal dari field Protocol Buffers bertipe `float` (presisi 32-bit).

![Hasil client gRPC untuk ID 2](images/20-gRPC%20Client%20Output.png)

## 5. Hasil Praktikum

| No. | Bagian         | Hasil                                                                                                                                      |
| --- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Database       | Tabel `aset_server` mempunyai satu primary key dan mencakup tipe `INT`, `CHAR`, `VARCHAR`, `BOOLEAN`, serta `FLOAT`; tersedia lima record. |
| 2   | GraphQL server | Endpoint `/graphql` menyediakan query `semuaServer` yang mengambil seluruh record aset server.                                             |
| 3   | GraphQL client | Client menerima dan mencetak lima record dari endpoint GraphQL.                                                                            |
| 4   | Kontrak gRPC   | `service.proto` mendefinisikan message aset, request berdasarkan ID, response satu aset, dan prosedur `GetServerById`.                     |
| 5   | Kompilasi gRPC | Kompilasi menghasilkan `service_pb2.py` dan `service_pb2_grpc.py` di `src/grpc`.                                                           |
| 6   | gRPC server    | Server berhasil berjalan pada port 50051 dan membaca data dari SQLite.                                                                     |
| 7   | gRPC client    | Request ID 2 berhasil mengembalikan data `srv-db-01`.                                                                                      |

## 6. Analisis

GraphQL dan gRPC sama-sama menyediakan akses terhadap data backend, tetapi cara client menyatakan kebutuhannya berbeda. Pada GraphQL, client mengirim query yang menyebutkan field yang ingin diambil. Query `semuaServer` meminta daftar record dan memilih keenam field. Dengan demikian, satu endpoint dapat menyajikan bentuk response yang ditentukan oleh query client.

Pada gRPC, kontrak komunikasi disepakati melalui `.proto`. Request tugas membawa satu `id`, sementara response membungkus satu objek `AsetServer`. Stub yang dihasilkan dari kompilasi digunakan client untuk memanggil prosedur remote seperti pemanggilan fungsi. Pemisahan definisi message dan service ini membuat kedua sisi perlu menggunakan versi definisi yang cocok.

Hasil GraphQL menunjukkan lima record dapat dibaca sekaligus. Hasil gRPC menunjukkan satu record dapat dicari berdasarkan ID, sehingga sesuai dengan tugas yang meminta pengambilan salah satu data. Kedua server menggunakan SQLite yang sama, tetapi masing-masing mengekspos antarmuka berbeda.

Screenshot awal berisi contoh materi untuk tabel `sdm`, sedangkan bukti tugas selanjutnya menggunakan tabel `aset_server`. Dalam menjalankan source tugas, `main.py` dan `client.py` GraphQL serta root `src/grpc/service.proto` dan file hasil kompilasinya adalah berkas yang sesuai. Perbedaan ini perlu diperhatikan agar contoh materi tidak disalahartikan sebagai hasil tugas.

## 7. Kendala dan Solusi

| Kendala atau hal yang perlu diperhatikan                                                                     | Solusi atau pemahaman                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Contoh GraphQL awal memakai tabel `sdm`, tidak sama dengan tabel tugas.                                      | Membedakan demonstrasi materi dari source dan hasil tugas yang menggunakan `aset_server`.                                                                  |
| Client gRPC memerlukan stub yang dihasilkan dari definisi proto yang sama dengan server.                     | Mengompilasi `src/grpc/service.proto` ke `src/grpc` dan menggunakan hasil generate di direktori tersebut.                                                  |
| Ada salinan file proto dan hasil generate di direktori server/client yang masih mendefinisikan `SdmService`. | Menggunakan file root `src/grpc/service.proto` dan hasil kompilasinya untuk source tugas `server.py` dan `client.py`.                                      |
| Nilai `float` dari gRPC tercetak sebagai `54.20000076293945`.                                                | Memahami bahwa tipe `float` Protocol Buffers menggunakan presisi 32-bit sehingga nilai desimal tertentu tidak selalu tercetak persis seperti nilai sumber. |
| Jika ID tidak tersedia, request gRPC tidak dapat mengembalikan record.                                       | Server mengirim status `NOT_FOUND`; pengujian tugas menggunakan ID 2 yang tersedia pada database.                                                          |

## 8. Kesimpulan

Praktikum pertemuan kesembilan berhasil menerapkan dua pola komunikasi layanan pada sistem terdistribusi. Strawberry dan FastAPI digunakan untuk menyediakan GraphQL endpoint yang mengembalikan seluruh lima data `aset_server`, dan client GraphQL berhasil mengambil serta mencetak hasilnya.

Untuk gRPC, kontrak layanan dibuat dalam Protocol Buffers dan dikompilasi menjadi modul Python. Server berjalan pada port 50051, sedangkan client berhasil meminta data dengan ID 2 dan menerima record `srv-db-01`. Praktikum menunjukkan GraphQL sesuai untuk query dengan pemilihan field oleh client, sedangkan gRPC menggunakan prosedur dan message yang ditentukan melalui kontrak `.proto`.

## 9. Referensi

1. Materi Praktikum Sistem Terdistribusi dan Terdesentralisasi, Modul 9: Arsitektur Microservices untuk Sistem Terdistribusi - GraphQL dan gRPC.
2. [Strawberry GraphQL](https://strawberry.rocks/).
3. [GraphQL Python Client (`gql`)](https://github.com/graphql-python/gql).
4. [gRPC Documentation](https://grpc.io/docs/).
5. [Protocol Buffers Documentation](https://protobuf.dev/).
