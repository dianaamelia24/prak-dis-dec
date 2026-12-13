# Laporan Praktikum Sistem Terdistribusi dan Terdesentralisasi

## Pertemuan 11: Sistem Terdesentralisasi, Blockchain dan Web 3.0

### Identitas

- Nama: **Diana Amelia**
- NIM: **255410042**
- Kelas: **Informatika-1**

## 1. Tujuan Praktikum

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

Pada praktikum ini digunakan algoritma SHA-256 melalui library `hashlib` pada Python. Algoritma SHA-256 menghasilkan nilai hash sepanjang 256 bit atau 64 karakter hexadecimal.

### 2.4 Ethereum

Ethereum merupakan platform blockchain publik yang mendukung transaksi digital dan penggunaan smart contract. Ethereum juga dapat digunakan sebagai lingkungan pengembangan aplikasi terdesentralisasi atau Decentralized Applications (DApps).

### 2.5 Web 3.0

Web 3.0 merupakan visi perkembangan internet yang berfokus pada desentralisasi, transparansi, dan kontrol pengguna atas data. Teknologi blockchain menjadi salah satu teknologi yang mendukung pengembangan Web 3.0.

## 3. Alat dan Bahan

Perangkat dan aplikasi yang digunakan dalam praktikum ini adalah:

| No. | Alat/Bahan              | Keterangan                              |
| --- | ----------------------- | --------------------------------------- |
| 1   | Laptop/PC               | Perangkat untuk menjalankan praktikum   |
| 2   | Windows                 | Sistem operasi                          |
| 3   | Python 3.14.7           | Bahasa pemrograman                      |
| 4   | Visual Studio Code      | Editor source code                      |
| 5   | Python hashlib          | Library untuk proses hashing            |
| 6   | Mozilla Firefox/Browser | Mengakses MetaMask dan faucet           |
| 7   | MetaMask                | Wallet Ethereum                         |
| 8   | Ethereum Sepolia        | Jaringan testnet                        |
| 9   | Chainlink Faucet        | Layanan untuk memperoleh token testnet  |
| 10  | GitHub                  | Penyimpanan dan pengumpulan source code |

## 4. Langkah Kerja Praktikum

### 4.1 Persiapan Lingkungan Praktikum

Praktikum dilakukan menggunakan sistem operasi Windows dengan Visual Studio Code sebagai editor dan Python sebagai bahasa pemrograman.

Langkah pertama adalah membuka folder proyek `prak-dis-dec` melalui Visual Studio Code. Selanjutnya, masuk ke folder `11` yang berisi source code.

Struktur folder yang digunakan adalah:

```text
prak-dis-dec/
└── 11/
    ├── blockchain_demo_01.py
    ├── CoreBlockchain.py
    ├── README.md
    └── UtdiBlockchain.py
```

Python yang digunakan pada praktikum ini adalah Python versi 3.14.7.

### 4.2 Praktikum 1 – Membuat Hash Menggunakan SHA-256

Pada tahap pertama dilakukan percobaan untuk menghasilkan hash dari sebuah teks menggunakan algoritma SHA-256.

Proses dilakukan langsung melalui Python Interactive Shell pada terminal Visual Studio Code tanpa membuat file Python tambahan.

Pertama, masuk ke direktori praktikum dan jalankan Python:

```powershell
cd 11
python
```

Setelah muncul tanda `>>>`, masukkan perintah berikut:

**1. Mengimpor library hashlib**

```python
import hashlib
```

Perintah ini digunakan untuk mengakses fungsi hashing yang tersedia pada library hashlib.

**2. Menentukan teks pertama**

```python
text = "UTDI"
```

Teks tersebut akan digunakan sebagai input dalam proses hashing.

**3. Melakukan proses SHA-256**

```python
hash_object = hashlib.sha256(text.encode('utf-8'))
```

Perintah tersebut mengubah teks menjadi format byte menggunakan UTF-8, kemudian memprosesnya menggunakan algoritma SHA-256.

**4. Mengubah hasil hash menjadi hexadecimal**

```python
hex_dig = hash_object.hexdigest()
```

**5. Menampilkan hasil hash**

```python
print(f"SHA-256 Hash: {hex_dig}")
```

Hasil percobaan pertama:

```text
SHA-256 Hash: e26d7d497c24e33ca2027102df133770c250847dd64280218fb7cb38a5127e64
```

Selanjutnya dilakukan percobaan kedua menggunakan teks:

```python
text = "Fakultas Teknologi Informasi"
hash_object = hashlib.sha256(text.encode('utf-8'))
hex_dig = hash_object.hexdigest()
print(f"SHA-256 Hash: {hex_dig}")
```

Hasil percobaan kedua:

```text
SHA-256 Hash: 55763386b23c14645c89874760dd19a42023e7b67b080e4d0d142ac82ef608fa

```

![Hasil Hashing](<images/1-Hasil hashing SHA-256.png>)

**Analisis hasil:**

Kedua teks menghasilkan nilai hash yang berbeda. Meskipun algoritma yang digunakan sama, perubahan input akan menghasilkan nilai hash yang berbeda.

Hal tersebut menunjukkan bahwa SHA-256 dapat digunakan untuk menghasilkan identitas digital dari suatu data. Dalam blockchain, hash berperan penting untuk menjaga integritas data dan membentuk hubungan antara blok.

### 4.3 Praktikum 2 – Membuat Blockchain Sederhana

Pada tahap kedua dilakukan pembuatan blockchain sederhana yang diberi nama UtdiBlockchain.

Praktikum menggunakan tiga source code yang telah disediakan oleh dosen, yaitu:

1. `CoreBlockchain.py`
2. `UtdiBlockchain.py`
3. `blockchain_demo_01.py`

#### A. CoreBlockchain.py

File `CoreBlockchain.py` digunakan untuk mendefinisikan struktur dasar sebuah blok.

Source code ini mengimpor dua library:

```python
import hashlib
import time
```

Library hashlib digunakan untuk menghasilkan hash, sedangkan time digunakan untuk mengambil waktu pembuatan blok.

Class `CoreBlockchain` memiliki beberapa atribut:

- `idx`: indeks atau nomor blok.
- `timestamp`: waktu ketika blok dibuat.
- `data`: informasi yang disimpan di dalam blok.
- `previous_hash`: hash dari blok sebelumnya.
- `nonce`: nilai yang digunakan dalam proses kriptografi.
- `hash`: hasil hashing dari isi blok.

Fungsi `count_hash()` digunakan untuk menggabungkan seluruh informasi blok menjadi satu data yang kemudian diproses menggunakan SHA-256.

Dengan demikian, setiap blok memiliki hash yang dihasilkan berdasarkan informasi yang terdapat di dalam blok tersebut.

#### B. UtdiBlockchain.py

File `UtdiBlockchain.py` digunakan untuk mengelola rangkaian blok.

Program mengimpor `CoreBlockchain.py` agar dapat membuat objek blok.

Class `UtdiBlockchain` memiliki beberapa fungsi utama:

**1. Konstruktor `__init__()`**

Digunakan untuk membuat tempat penyimpanan blok berupa list kosong dan menjalankan fungsi pembuatan Genesis Block.

**2. Fungsi `init_genesis_block()`**

Digunakan untuk membuat blok pertama dalam blockchain.

Genesis Block merupakan blok awal yang menjadi dasar pembentukan rangkaian blockchain.

Blok pertama memiliki indeks 0, data berupa "Blok Genesis / Awal", dan previous hash bernilai "0".

**3. Fungsi `add_block()`**

Digunakan untuk menambahkan blok baru ke dalam blockchain.

Ketika blok baru dibuat, program mengambil hash dari blok terakhir dan menggunakannya sebagai previous hash blok berikutnya.

Mekanisme tersebut membuat setiap blok saling terhubung.

#### C. blockchain_demo_01.py

File `blockchain_demo_01.py` merupakan program utama yang digunakan untuk menjalankan simulasi blockchain.

Program terlebih dahulu mengimpor UtdiBlockchain dan membuat objek blockchain:

```python
import UtdiBlockchain

informatika_blockchain = UtdiBlockchain.UtdiBlockchain()
```

Selanjutnya, program menambahkan dua data transaksi:

```python
informatika_blockchain.add_block(
    "Bambang transfer ke Zaky sebesar 5 koin"
)

informatika_blockchain.add_block(
    "Zaky transfer ke Didik sebesar 10 koin"
)
```

Setelah transaksi ditambahkan, program menggunakan perulangan `for` untuk menampilkan isi seluruh blok.

Informasi yang ditampilkan meliputi nomor blok, data transaksi, hash sebelumnya, dan hash sekarang.

### 4.4 Menjalankan Program Blockchain

Setelah memeriksa ketiga source code, program dijalankan melalui terminal Visual Studio Code.

Pastikan terminal berada di dalam direktori `11`.

Perintah yang digunakan:

```powershell
python blockchain_demo_01.py
```

Program kemudian menjalankan proses pembuatan Genesis Block dan menambahkan dua blok transaksi.

Hasil yang diharapkan terdiri atas tiga blok:

![Hasil Tiga Blok](<images/2-Hasil eksekusi tiga blok blockchain.png>)

**Analisis hasil:**

Program berhasil membentuk blockchain sederhana yang terdiri atas satu Genesis Block dan dua blok transaksi.

Setiap blok mempunyai hash yang berbeda sesuai isi datanya. Blok berikutnya menyimpan hash dari blok sebelumnya sebagai previous hash.

Hal ini menunjukkan mekanisme keterhubungan antarblok dalam blockchain.

### 4.5 Praktikum 3 – Pengenalan Ethereum dan MetaMask

Pada tahap ketiga dilakukan pengenalan Ethereum sebagai salah satu platform blockchain publik.

Ethereum mendukung transaksi digital dan smart contract. Untuk berinteraksi dengan jaringan Ethereum diperlukan sebuah account yang dapat dibuat menggunakan wallet.

Pada praktikum ini digunakan MetaMask.

**A. Instalasi MetaMask**

![Menginstal Metamask](<images/3-Install Metamask.jpeg>)

Langkah-langkah yang dilakukan:

1. Membuka browser.
2. Mengakses website resmi MetaMask atau halaman ekstensi browser.
3. Menginstal ekstensi MetaMask.
4. Menambahkan ekstensi ke browser.
5. Membuka MetaMask setelah instalasi selesai.

**B. Membuat wallet MetaMask**

![Membuat Akun Metamask](<images/4-Membuat Akun Metamask.jpeg>)

Langkah-langkah yang dilakukan:

1. Membuka ekstensi MetaMask.
2. Memilih opsi pembuatan wallet baru.
3. Mengikuti proses konfigurasi wallet.
4. Membuat password.
5. Menyimpan Recovery Phrase secara aman.
6. Melakukan verifikasi Recovery Phrase sesuai instruksi MetaMask.
7. Menyelesaikan proses pembuatan account.

Setelah proses tersebut selesai, wallet MetaMask dapat digunakan untuk mengakses jaringan Ethereum.

Recovery Phrase dan Private Key tidak disertakan dalam laporan karena merupakan informasi rahasia.

### 4.6 Mengaktifkan Ethereum Sepolia Testnet

![Mengaktifkan Jaringan Sepolia](<images/6-Mengaktifkan Jaringan Sepoila.png>)

Ethereum memiliki jaringan pengujian yang disebut testnet. Dalam praktikum ini digunakan jaringan Sepolia.

Sepolia digunakan untuk mencoba transaksi dan mengenal proses blockchain tanpa harus menggunakan ETH sungguhan.

Langkah-langkah yang dilakukan:

1. Membuka MetaMask.
2. Membuka menu Networks.
3. Mengaktifkan opsi Show test networks.
4. Memilih jaringan Sepolia.
5. Memastikan jaringan Sepolia menjadi jaringan aktif.

Setelah jaringan Sepolia dipilih, wallet dapat digunakan untuk berinteraksi dengan jaringan pengujian tersebut.

### 4.7 Menggunakan Chainlink Faucet

![Menggunakan Chainlink](<images/7-Proses permintaan token Get Tokens.png>)

![Mengirim Get Tokens](<images/8-Mengirim Get Tokens.png>)

Untuk memperoleh token ETH testnet, praktikum menggunakan Chainlink Faucet.

Website yang digunakan:

[https://faucets.chain.link/](https://faucets.chain.link/)

Langkah-langkah yang dilakukan:

1. Membuka website Chainlink Faucet.
2. Memilih jaringan Ethereum Sepolia.
3. Memasukkan atau menghubungkan alamat wallet MetaMask.
4. Memilih MetaMask sebagai wallet yang digunakan.
5. Mengikuti proses koneksi wallet.
6. Memeriksa permintaan yang muncul pada MetaMask.
7. Mengikuti proses permintaan token melalui faucet.
8. Memeriksa hasil permintaan dan saldo wallet pada jaringan Sepolia.

Token SepoliaETH merupakan token pengujian yang tidak memiliki nilai seperti ETH pada jaringan utama Ethereum.

**Analisis hasil:**

![Akun Metamask Diaktifkan Dengan Sepoila](<images/9-Akun MetaMask berhasil dibuat dan Sepolia aktif.png>)

Penggunaan MetaMask memberikan pemahaman mengenai cara membuat account untuk berinteraksi dengan jaringan Ethereum.

Penggunaan Sepolia dan Chainlink Faucet memperkenalkan proses penggunaan token testnet sebagai sarana pengujian blockchain tanpa harus menggunakan aset digital sungguhan.

## 5. Hasil dan Pembahasan

### 5.1 Hasil Praktikum Hash

Dari percobaan hashing menggunakan SHA-256 diperoleh dua nilai hash:

| Input                        | Hasil                                                              |
| ---------------------------- | ------------------------------------------------------------------ |
| UTDI                         | `e26d7d497c24e33ca2027102df133770c250847dd64280218fb7cb38a5127e64` |
| Fakultas Teknologi Informasi | `55763386b23c14645c89874760dd19a42023e7b67b080e4d0d142ac82ef608fa` |

Hasil tersebut menunjukkan bahwa setiap input menghasilkan nilai hash yang berbeda dengan panjang tetap 64 karakter hexadecimal.

### 5.2 Hasil Praktikum Blockchain

Program blockchain sederhana menggunakan tiga source code berhasil disusun dan dijalankan.

Blockchain terdiri atas:

1. Genesis Block sebagai blok pertama.
2. Blok transaksi Bambang ke Zaky sebesar 5 koin.
3. Blok transaksi Zaky ke Didik sebesar 10 koin.

Setiap blok memiliki data dan nilai hash masing-masing. Hubungan previous hash digunakan untuk menghubungkan blok yang satu dengan blok berikutnya.

### 5.3 Hasil Praktikum Ethereum dan MetaMask

Pada tahap pengenalan Ethereum dilakukan pembuatan wallet MetaMask dan pengaturan jaringan Sepolia.

Selain itu, dilakukan pengenalan Chainlink Faucet untuk memperoleh token testnet yang dapat digunakan dalam pengujian jaringan Ethereum.

Dokumentasi akhir wallet dan saldo SepoliaETH disesuaikan dengan kondisi aktual MetaMask ketika praktikum dilakukan.

## 6. Tugas Praktikum

### 6.1 Tugas 1 – Kesimpulan Proses Hash

Berdasarkan percobaan yang telah dilakukan menggunakan library hashlib pada Python, dapat diketahui bahwa algoritma SHA-256 digunakan untuk mengubah suatu teks menjadi nilai hash berbentuk hexadecimal dengan panjang 256 bit atau 64 karakter.

Pada percobaan pertama menggunakan teks "UTDI", diperoleh nilai hash:

```text
e26d7d497c24e33ca2027102df133770c250847dd64280218fb7cb38a5127e64
```

Pada percobaan kedua menggunakan teks "Fakultas Teknologi Informasi", diperoleh nilai hash:

```text
55763386b23c14645c89874760dd19a42023e7b67b080e4d0d142ac82ef608fa
```

Dari hasil tersebut dapat disimpulkan bahwa setiap teks menghasilkan nilai hash yang berbeda. Hashing merupakan proses satu arah sehingga nilai hash tidak dapat dikembalikan secara langsung menjadi teks aslinya.

Dalam teknologi blockchain, hashing digunakan untuk mengidentifikasi data, membantu menjaga integritas informasi, dan menghubungkan blok satu dengan blok lainnya.

### 6.2 Tugas 2 – Penjelasan Source Code

**1. CoreBlockchain.py**

CoreBlockchain.py merupakan source code yang digunakan untuk membuat struktur dasar blok dalam blockchain.

Program ini menggunakan library hashlib untuk menghasilkan hash SHA-256 dan library time untuk mencatat waktu pembuatan blok.

Setiap blok memiliki atribut berupa indeks, timestamp, data, previous hash, nonce, dan hash.

Fungsi `count_hash()` digunakan untuk menghasilkan hash berdasarkan seluruh isi blok.

**2. UtdiBlockchain.py**

UtdiBlockchain.py merupakan source code yang digunakan untuk mengelola kumpulan blok.

Program ini mengimpor CoreBlockchain.py untuk membuat objek blok. Ketika objek UtdiBlockchain dibuat, program secara otomatis membuat Genesis Block sebagai blok pertama.

Fungsi `add_block()` digunakan untuk menambahkan blok baru dengan mengambil hash dari blok sebelumnya.

**3. blockchain_demo_01.py**

blockchain_demo_01.py merupakan program utama untuk menjalankan simulasi blockchain.

Program ini membuat objek UtdiBlockchain, kemudian menambahkan dua transaksi, yaitu Bambang mengirimkan 5 koin kepada Zaky dan Zaky mengirimkan 10 koin kepada Didik.

Selanjutnya, program menampilkan seluruh isi blockchain melalui perulangan `for`.

**Kesimpulan Tugas 2:**

Ketiga source code tersebut saling terintegrasi untuk membangun blockchain sederhana. CoreBlockchain.py bertugas membuat blok dan menghasilkan hash, UtdiBlockchain.py mengelola rangkaian blok, sedangkan blockchain_demo_01.py menjalankan simulasi dan menampilkan hasil blockchain.

### 6.3 Tugas 3 – Istilah Blockchain dan Pengembangan DApps

#### A. DApps (Decentralized Applications)

DApps merupakan aplikasi terdesentralisasi yang berjalan menggunakan teknologi blockchain atau jaringan terdesentralisasi.

Aplikasi ini tidak sepenuhnya bergantung pada server pusat dan dapat memanfaatkan smart contract untuk menjalankan fungsi tertentu.

#### B. NFT (Non-Fungible Token)

NFT merupakan token digital yang memiliki identitas unik dan tidak dapat dipertukarkan secara langsung dengan token lain yang dianggap identik.

NFT dapat digunakan untuk merepresentasikan kepemilikan aset digital seperti karya seni, koleksi digital, dan aset virtual.

#### C. DEX (Decentralized Exchange)

DEX merupakan platform pertukaran aset cryptocurrency yang menggunakan sistem terdesentralisasi.

Pengguna dapat melakukan pertukaran aset digital tanpa bergantung sepenuhnya pada perantara terpusat.

Contohnya adalah Uniswap.

#### D. Tokenization

Tokenization merupakan proses mengubah representasi suatu aset atau hak menjadi token digital yang dapat dikelola menggunakan teknologi blockchain.

Contohnya adalah tokenisasi properti dan aset digital.

#### E. Stablecoins

Stablecoins merupakan cryptocurrency yang dirancang untuk mempertahankan nilai relatif stabil dengan mengacu pada aset tertentu, misalnya dolar Amerika Serikat.

Contohnya adalah USDT dan USDC.

#### F. Peranti Pengembangan DApps pada Ethereum

Jika akan membangun DApps pada jaringan Ethereum, terdapat beberapa perangkat pengembangan yang dapat digunakan, yaitu:

**1. Remix IDE**

Remix IDE merupakan lingkungan pengembangan yang digunakan untuk menulis, menguji, melakukan kompilasi, dan deployment smart contract.

Remix IDE dipilih karena dapat digunakan melalui browser sehingga memudahkan proses pengembangan tanpa memerlukan instalasi lingkungan pengembangan yang kompleks.

Website: [https://remix.ethereum.org/](https://remix.ethereum.org/)

**2. Solidity**

Solidity merupakan bahasa pemrograman yang digunakan untuk membuat smart contract pada Ethereum.

Solidity dipilih karena dirancang khusus untuk pengembangan smart contract dan mendukung pembuatan fungsi serta aturan yang dijalankan pada blockchain.

Website: [https://soliditylang.org/](https://soliditylang.org/)

**3. MetaMask**

MetaMask merupakan wallet yang digunakan untuk mengelola account Ethereum dan menghubungkan pengguna dengan aplikasi terdesentralisasi.

MetaMask juga digunakan untuk memberikan persetujuan transaksi ketika pengguna berinteraksi dengan jaringan blockchain.

Website: [https://metamask.io/](https://metamask.io/)

**4. Hardhat**

Hardhat merupakan lingkungan pengembangan yang membantu proses pembuatan, pengujian, dan deployment smart contract.

Hardhat dipilih karena menyediakan fasilitas pengembangan dan pengujian yang membantu pengembang dalam membangun aplikasi berbasis Ethereum.

Website: [https://hardhat.org/](https://hardhat.org/)

**Kesimpulan Tugas 3:**

Remix IDE, Solidity, MetaMask, dan Hardhat merupakan perangkat yang dapat saling melengkapi dalam proses pengembangan DApps pada Ethereum.

Remix IDE digunakan sebagai lingkungan pengembangan, Solidity sebagai bahasa pemrograman smart contract, MetaMask sebagai wallet untuk berinteraksi dengan jaringan Ethereum, sedangkan Hardhat membantu proses pengujian dan deployment smart contract.

## 10. Kesimpulan

Berdasarkan praktikum Modul 11 tentang Sistem Terdesentralisasi, Blockchain, dan Web 3.0, dapat disimpulkan bahwa blockchain merupakan salah satu teknologi yang digunakan untuk mengimplementasikan sistem terdesentralisasi.

Dalam praktikum ini dilakukan percobaan hashing menggunakan algoritma SHA-256. Hasil percobaan menunjukkan bahwa setiap teks menghasilkan nilai hash yang berbeda dengan panjang tetap 256 bit atau 64 karakter hexadecimal.

Selanjutnya dilakukan pembuatan blockchain sederhana menggunakan bahasa pemrograman Python melalui tiga source code, yaitu CoreBlockchain.py, UtdiBlockchain.py, dan blockchain_demo_01.py.

Hasil simulasi memperlihatkan bahwa blockchain terdiri atas Genesis Block dan blok-blok transaksi yang saling terhubung melalui mekanisme previous hash.

Selain itu, dilakukan pengenalan Ethereum melalui pembuatan wallet MetaMask, pengaktifan jaringan Sepolia, serta penggunaan Chainlink Faucet untuk mempelajari token testnet.

Melalui seluruh kegiatan praktikum ini, diperoleh pemahaman mengenai proses hashing, struktur blockchain, hubungan antarblok, penggunaan wallet Ethereum, serta konsep dasar teknologi Web 3.0.

---

## 11. Referensi

1. Purnomosidi, B. (2026). _Modul 11 – Sistem Terdesentralisasi, Blockchain dan Web 3.0_. Praktikum Sistem Terdistribusi dan Terdesentralisasi, Universitas Teknologi Digital Indonesia.
2. Python Software Foundation. Dokumentasi Python: [https://docs.python.org/3/](https://docs.python.org/3/)
3. Ethereum Foundation. Dokumentasi Ethereum: [https://ethereum.org/](https://ethereum.org/)
4. MetaMask. Website resmi: [https://metamask.io/](https://metamask.io/)
5. Chainlink. Faucet: [https://faucets.chain.link/](https://faucets.chain.link/)
6. Remix IDE: [https://remix.ethereum.org/](https://remix.ethereum.org/)
7. Solidity: [https://soliditylang.org/](https://soliditylang.org/)
8. Hardhat: [https://hardhat.org/](https://hardhat.org/)
