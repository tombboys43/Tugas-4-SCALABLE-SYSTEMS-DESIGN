# Simulasi CAP Theorem Menggunakan Flask

## Deskripsi Project

Project ini merupakan simulasi sederhana konsep **CAP Theorem** pada sistem terdistribusi menggunakan bahasa pemrograman **Python** dan framework **Flask**.

Simulasi ini menggunakan tiga node/server yang menyimpan data saldo yang sama. Setiap node memiliki database lokal sederhana berupa dictionary Python. Node utama, yaitu **Server A**, bertugas menerima proses update saldo dari client, kemudian mencoba melakukan replikasi data ke **Server B** dan **Server C**.

Project ini dibuat untuk memahami bagaimana sistem terdistribusi menghadapi masalah **Consistency**, **Availability**, dan **Partition Tolerance** ketika beberapa node berjalan normal atau mengalami gangguan.

---

## Konsep CAP Theorem

CAP Theorem menyatakan bahwa dalam sistem terdistribusi, sistem tidak dapat menjamin tiga aspek berikut secara sempurna pada waktu yang sama:

1. **Consistency**  
   Semua node memiliki data yang sama setelah terjadi perubahan.

2. **Availability**  
   Sistem tetap memberikan respons terhadap request client meskipun ada node yang gagal.

3. **Partition Tolerance**  
   Sistem tetap dapat berjalan walaupun terjadi gangguan komunikasi antar node.

Dalam simulasi ini, ketika semua server berjalan normal, data saldo akan disinkronkan dari Server A ke Server B dan Server C. Namun, ketika salah satu node mati atau tidak dapat dihubungi, proses replikasi ke node tersebut akan gagal sehingga data antar node dapat menjadi tidak konsisten.

---

## Arsitektur Simulasi

Project ini terdiri dari tiga server dan satu client.

```text
Client
  |
  | Update saldo
  v
Server A / Node A
  |
  | Replikasi data
  |----------------> Server B / Node B
  |
  |----------------> Server C / Node C
```

### Pembagian Node

| File | Port | Peran |
|---|---:|---|
| `serverA.py` | `5000` | Node utama yang menerima update saldo dari client |
| `serverB.py` | `5001` | Node replica yang menerima update dari Server A |
| `serverC.py` | `5002` | Node replica yang menerima update dari Server A |
| `client.py` | - | Program menu untuk membaca dan mengubah data saldo |

---

## Struktur Folder

```text
CAP-Theorem/
│
├── serverA.py
├── serverB.py
├── serverC.py
└── client.py
```

---

## Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman utama |
| Flask | Membuat REST API sederhana pada setiap server |
| Requests | Mengirim request HTTP antar server dan dari client |
| Dictionary Python | Simulasi database lokal pada setiap node |

---

## Instalasi

Pastikan Python sudah terinstall di komputer.

Cek versi Python:

```bash
python --version
```

Install library yang dibutuhkan:

```bash
pip install flask requests
```

Jika menggunakan beberapa versi Python, bisa gunakan:

```bash
py -m pip install flask requests
```

---

## Cara Menjalankan Simulasi

Project ini membutuhkan beberapa terminal karena setiap server berjalan pada proses yang berbeda.

### 1. Jalankan Server A

Buka terminal pertama, masuk ke folder project:

```bash
cd CAP-Theorem
```

Jalankan:

```bash
python serverA.py
```

Server A akan berjalan pada:

```text
http://localhost:5000
```

---

### 2. Jalankan Server B

Buka terminal kedua:

```bash
cd CAP-Theorem
python serverB.py
```

Server B akan berjalan pada:

```text
http://localhost:5001
```

---

### 3. Jalankan Server C

Buka terminal ketiga:

```bash
cd CAP-Theorem
python serverC.py
```

Server C akan berjalan pada:

```text
http://localhost:5002
```

---

### 4. Jalankan Client

Buka terminal keempat:

```bash
cd CAP-Theorem
python client.py
```

Setelah client dijalankan, akan muncul menu:

```text
1. Lihat Data Node A
2. Lihat Data Node B
3. Lihat Data Node C
4. Update Saldo
5. Keluar
```

---

## Cara Menggunakan Program

### Melihat Data Node A

Pilih menu:

```text
1
```

Output awal:

```text
{'saldo': 1000}
```

### Melihat Data Node B

Pilih menu:

```text
2
```

Output awal:

```text
{'saldo': 1000}
```

### Melihat Data Node C

Pilih menu:

```text
3
```

Output awal:

```text
{'saldo': 1000}
```

### Update Saldo

Pilih menu:

```text
4
```

Masukkan saldo baru, misalnya:

```text
Saldo baru : 1500
```

Jika semua server berjalan normal, Server A akan memperbarui data lokalnya dan mengirim update ke Server B dan Server C.

Output:

```text
{'status': 'berhasil', 'data': {'saldo': 1500}}
```

Setelah itu, jika membaca semua node, hasilnya akan sama:

```text
Node A: {'saldo': 1500}
Node B: {'saldo': 1500}
Node C: {'saldo': 1500}
```

Kondisi ini menunjukkan bahwa data antar node masih konsisten.

---

## Skenario Simulasi CAP Theorem

## Skenario 1: Semua Node Berjalan Normal

Langkah:

1. Jalankan `serverA.py`.
2. Jalankan `serverB.py`.
3. Jalankan `serverC.py`.
4. Jalankan `client.py`.
5. Pilih menu `4` untuk update saldo.
6. Baca data dari Node A, Node B, dan Node C.

Contoh:

```text
Saldo awal semua node = 1000
Update saldo menjadi 1500
```

Hasil:

```text
Node A = 1500
Node B = 1500
Node C = 1500
```

Analisis:

Pada kondisi ini, sistem berhasil menjaga **Consistency** karena semua node memiliki nilai saldo yang sama.

---

## Skenario 2: Salah Satu Node Mati

Langkah:

1. Jalankan semua server dan client.
2. Matikan Server B dengan menekan `CTRL + C` pada terminal Server B.
3. Di client, pilih menu `4` untuk update saldo.
4. Masukkan saldo baru, misalnya `2000`.

Pada terminal Server A akan muncul pesan:

```text
Node B gagal
```

Hasil yang mungkin terjadi:

```text
Node A = 2000
Node B = tidak bisa diakses atau masih data lama setelah dijalankan ulang
Node C = 2000
```

Analisis:

Server A tetap menerima update dari client walaupun Server B gagal menerima replikasi. Artinya sistem tetap memberikan respons, tetapi data antar node tidak sepenuhnya konsisten.

Kondisi ini menunjukkan trade-off antara:

- **Availability**: Server A tetap menerima request update.
- **Consistency**: Data antar node dapat berbeda karena Server B gagal diperbarui.

---

## Skenario 3: Data Tidak Sinkron Setelah Node Gagal

Langkah:

1. Matikan Server C.
2. Update saldo melalui client ke nilai `3000`.
3. Jalankan kembali Server C.
4. Baca data dari Node A, Node B, dan Node C.

Hasil yang dapat terlihat:

```text
Node A = 3000
Node B = 3000
Node C = 1000
```

Analisis:

Server C kembali menggunakan nilai awal karena database yang digunakan hanya dictionary di memory. Tidak ada mekanisme recovery atau sinkronisasi ulang setelah server hidup kembali.

Hal ini menunjukkan bahwa sistem belum menerapkan **eventual consistency**, karena node yang tertinggal tidak otomatis mengejar data terbaru dari node lain.

---

## Endpoint API

### Server A

#### Membaca Data Node A

```http
GET http://localhost:5000/read
```

Response:

```json
{
  "saldo": 1000
}
```

#### Update Saldo dari Client

```http
POST http://localhost:5000/write
```

Body:

```json
{
  "saldo": 1500
}
```

Response:

```json
{
  "status": "berhasil",
  "data": {
    "saldo": 1500
  }
}
```

#### Update dari Node Lain

```http
POST http://localhost:5000/update
```

Body:

```json
{
  "saldo": 1500
}
```

Response:

```json
{
  "status": "sinkron"
}
```

---

### Server B

#### Membaca Data Node B

```http
GET http://localhost:5001/read
```

#### Menerima Update dari Server A

```http
POST http://localhost:5001/update
```

---

### Server C

#### Membaca Data Node C

```http
GET http://localhost:5002/read
```

#### Menerima Update dari Server A

```http
POST http://localhost:5002/update
```

---

## Contoh Alur Simulasi

```text
1. Client membaca data Node A
   Output: {'saldo': 1000}

2. Client membaca data Node B
   Output: {'saldo': 1000}

3. Client membaca data Node C
   Output: {'saldo': 1000}

4. Client update saldo menjadi 1500
   Server A memperbarui data lokal
   Server A mengirim update ke Server B
   Server A mengirim update ke Server C

5. Client membaca ulang semua node
   Node A: {'saldo': 1500}
   Node B: {'saldo': 1500}
   Node C: {'saldo': 1500}
```

Jika salah satu node mati:

```text
1. Server B dimatikan
2. Client update saldo menjadi 2000
3. Server A berhasil update
4. Server C berhasil update
5. Server B gagal menerima update
```

Hasil:

```text
Node A: {'saldo': 2000}
Node B: gagal diakses atau data lama
Node C: {'saldo': 2000}
```

---

## Analisis CAP pada Simulasi

| Kondisi | Consistency | Availability | Partition Tolerance | Penjelasan |
|---|---|---|---|---|
| Semua node aktif | Terjaga | Terjaga | Belum diuji gangguan | Semua node menerima update yang sama |
| Salah satu node mati | Tidak sepenuhnya terjaga | Server A tetap tersedia | Sebagian ditunjukkan | Update tetap diterima walaupun replica gagal |
| Node hidup kembali | Tidak otomatis konsisten | Tersedia kembali | Ada gap sinkronisasi | Tidak ada mekanisme recovery data |

---

## Kesimpulan

Simulasi ini menunjukkan bahwa dalam sistem terdistribusi, menjaga data tetap konsisten di semua node bukan hal yang sederhana. Ketika semua node berjalan normal, proses replikasi dapat membuat data tetap sama. Namun, ketika salah satu node mati atau tidak dapat dihubungi, data pada node tersebut dapat tertinggal.

Pada implementasi ini, sistem cenderung tetap menerima update melalui Server A meskipun node lain gagal. Dengan demikian, sistem lebih menonjolkan sisi **Availability** pada Server A, tetapi mengorbankan **Consistency** antar node ketika terjadi gangguan.

Agar sistem menjadi lebih baik, diperlukan mekanisme tambahan seperti:

- Retry replikasi
- Queue untuk update tertunda
- Log perubahan data
- Conflict resolution
- Sinkronisasi ulang ketika node hidup kembali
- Database terdistribusi yang mendukung replication protocol

---

## Catatan Penting

Project ini hanya simulasi sederhana untuk pembelajaran. Sistem ini belum memiliki:

- Database permanen
- Authentication
- Retry mechanism
- Consensus protocol
- Conflict resolution
- Automatic recovery
- Eventual consistency otomatis

Data akan kembali ke nilai awal jika server dimatikan dan dijalankan ulang karena data hanya disimpan di memory program.

---

## Author

**Tommy Kurniawan**  
Tugas Simulasi CAP Theorem  
Scalable Systems Design  
2026
