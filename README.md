# Kafe AOA: Game Simulasi Kafe Bertema Capybara Berbasis OOP

**Laporan Ujian Akhir Semester, Mata Kuliah Pemrograman Berorientasi Objek**

| Nama | NIM |
|---|---|
| Muhammad Satriyo Fajar Pangestu | 25091397015 |
| Zulfa Durotun Nafisyah | 25091397051 |
| Alya Nurin Fadilah | 25091397097 |

Kelas 2025I · Departemen Manajemen Informatika · Fakultas Vokasi · Universitas Negeri Surabaya · 2026

Repositori: https://github.com/alyanurin60-hash/PBO-AOA

## Abstrak

Kafe AOA adalah game simulasi kafe berbasis Python dan Tkinter. Pemain berperan sebagai pelayan yang melayani antrean capybara dengan menu yang benar sebelum kesabaran mereka habis. Projek ini dibuat untuk menerapkan tiga prinsip utama pemrograman berorientasi objek, yaitu encapsulation, inheritance, dan polymorphism, serta penggunaan struktur data deque dan dict. Logika permainan dipisahkan dari tampilan sehingga kode modular dan mudah dikembangkan.

## BAB I Pendahuluan

### 1.1 Latar Belakang

Ujian Akhir Semester mata kuliah Pemrograman Berorientasi Objek meminta mahasiswa mengembangkan aplikasi berbasis OOP dengan bahasa pemrograman pilihan sendiri. Kelompok kami memilih game simulasi karena perilaku objek di dalam game mudah divisualisasikan dan diuji.

Tema kafe dipilih karena pelanggan di kafe memiliki sifat yang berbeda-beda: ada yang sabar, ada yang terburu-buru, dan ada yang istimewa. Meskipun berbeda, semuanya tetap pelanggan. Situasi ini sesuai dengan konsep pewarisan dan polymorphism, yaitu satu kelas induk dengan beberapa kelas turunan yang berperilaku berbeda tetapi diperlakukan melalui antarmuka yang sama. Tokoh capybara dipilih agar tampilan terasa ramah dan unik.

### 1.2 Tujuan

1. Menerapkan konsep OOP dalam proyek nyata berupa game.
2. Menerapkan tiga prinsip OOP: encapsulation, inheritance, dan polymorphism.
3. Menggunakan struktur data deque dan dict.
4. Membuat aplikasi desktop dengan antarmuka grafis (GUI) menggunakan Tkinter.
5. Menyusun dokumentasi berupa class diagram, penjelasan fitur, alur aplikasi, dan laporan.

### 1.3 Ruang Lingkup dan Teknologi

- Bahasa pemrograman Python 3 dan pustaka Tkinter untuk antarmuka grafis (bawaan Python).
- `collections.deque` untuk antrean dan modul `random` untuk unsur acak.
- Aplikasi desktop untuk satu pemain, tanpa database. Seluruh data permainan disimpan di memori selama permainan berjalan.
- `pygame` bersifat opsional, hanya untuk musik latar dan efek suara yang dapat berbunyi bersamaan.

## BAB II Deskripsi Aplikasi

### 2.1 Gambaran Umum

Kafe AOA adalah game simulasi sederhana. Pemain menjadi pelayan kafe yang melayani antrean pelanggan berwujud capybara. Pemain harus melayani pelanggan paling depan dengan menu yang benar sebelum kesabarannya habis. Satu hari permainan berlangsung 90 detik, dan hasil akhirnya berupa pendapatan serta jumlah pelanggan yang dilayani.

### 2.2 Aturan Permainan

1. Pelanggan datang secara acak dan mengantre, maksimal 5 orang.
2. Setiap pelanggan membawa pesanan berisi 1 sampai 3 menu yang ditampilkan di balon di atas kepalanya.
3. Pemain melihat pesanan pelanggan paling kiri, lalu mengklik menu yang sesuai. Semua menu di balon harus diberikan (urutan bebas), dan menu yang sudah diberikan diberi tanda centang.
4. Jika seluruh pesanan lengkap, pelanggan puas, uang bertambah sebesar harga ditambah tip, dan pelanggan keluar dari antrean.
5. Jika menu salah, kesabaran pelanggan berkurang 3.
6. Jika kesabaran habis, pelanggan pergi marah dan reputasi turun (VIP turun 2, jenis lain turun 1).
7. Permainan berakhir ketika waktu 90 detik habis atau reputasi mencapai 0.

### 2.3 Jenis Pelanggan

*Tabel 1. Jenis pelanggan*

| Jenis | Kesabaran dasar | Tip | Denda marah |
|---|---|---|---|
| Sabar | 22 detik | Tidak ada | 1 bintang |
| Terburu | 10 detik | Rp8.000 jika dilayani cepat (sisa kesabaran di atas 50%) | 1 bintang |
| VIP | 14 detik | 50% dari harga | 2 bintang |

Setiap jenis ditampilkan sebagai capybara dengan topi berbeda: Sabar (tunas atau bunga), Terburu (jeruk atau tomat), dan VIP (mahkota atau topi tinggi). Capybara VIP memakai dasi kupu-kupu dan capybara Terburu memakai syal. Ekspresi wajah berubah mengikuti sisa kesabaran: tenang, gelisah, lalu marah.

### 2.4 Menu dan Harga

*Tabel 2. Menu dan harga*

| Menu | Harga |
|---|---|
| Kopi | Rp15.000 |
| Teh | Rp10.000 |
| Roti | Rp12.000 |
| Kue | Rp18.000 |

### 2.5 Tingkat Kesulitan

*Tabel 3. Tingkat kesulitan*

| Level | Keterangan |
|---|---|
| Easy | Pesanan 1-2 menu, kesabaran lebih lama |
| Normal | Pesanan 1-3 menu, sesuai aturan dasar |
| Hard | Pesanan sampai 3 menu, kesabaran cepat habis dan acak |

Pemain memilih level pada layar awal dan dapat mengganti level lewat tombol Ganti Level di akhir permainan.

## BAB III Perancangan

### 3.1 Class Diagram

![Class diagram Kafe AOA]
```mermaid
classDiagram
direction TB

class Tk {
    <<tkinter>>
    tkinter
}

class AplikasiCapybara {
    +kafe : Kafe
    +suara : Suara
    +level : str
    -cache_gambar : dict
    +pilih_level()
    +mulai()
    +detak()
    +klik(menu)
    +gambar()
    +akhir()
}

class Suara {
    -__bisu : bool
    -__mode : str
    +putar(nama)
    +musik_mulai()
    +musik_berhenti()
    +ganti_bisu()
}

class Kafe {
    +antrean : deque
    -__uang : int
    -__reputasi : int
    +waktu : int
    +dilayani : int
    +uang() : int
    +reputasi() : int
    +ubah_reputasi(n)
    +selesai() : bool
    +detik() : list
    +layani(menu) : str
}

class MENU {
    dict nama_menu : harga
}

class Pelanggan {
    <<abstract>>
    +EMOJI, NAMA : str
    +KESABARAN, DENDA_MARAH : int
    -__sabar : int
    #maks_sabar : int
    +pesanan : list
    +sisa_pesanan : list
    +sabar() : int
    +tunggu(detik)
    +kurangi_sabar(n)
    +marah() : bool
    +hitung_tip(harga) : int
}

class Sabar {
    KESABARAN = 22
}

class Terburu {
    KESABARAN = 10
    +hitung_tip(harga) : int
}

class VIP {
    KESABARAN = 14
    DENDA_MARAH = 2
    +hitung_tip(harga) : int
}

Tk <|-- AplikasiCapybara
AplikasiCapybara --> Kafe : mengelola
AplikasiCapybara --> Suara : memakai
Kafe "1" o-- "0..5" Pelanggan : antrean
Pelanggan <|-- Sabar
Pelanggan <|-- Terburu
Pelanggan <|-- VIP
Kafe ..> MENU : harga
Pelanggan ..> MENU : pesanan

style Tk fill:#e5e7eb,stroke:#6b7280,color:#111827
style AplikasiCapybara fill:#dbeafe,stroke:#3b82f6,color:#111827
style Suara fill:#ccfbf1,stroke:#0d9488,color:#111827
style Kafe fill:#fef3c7,stroke:#d97706,color:#111827
style MENU fill:#fee2e2,stroke:#dc2626,color:#111827
style Pelanggan fill:#dcfce7,stroke:#16a34a,color:#111827
style Sabar fill:#dcfce7,stroke:#16a34a,color:#111827
style Terburu fill:#ffedd5,stroke:#ea580c,color:#111827
style VIP fill:#ede9fe,stroke:#7c3aed,color:#111827
```

*Gambar 1. Class diagram Kafe AOA*

Nama miring menandai kelas abstrak. Tanda `-` berarti private, `#` protected, dan `+` public.

*Tabel 4. Peran setiap kelas*

| Kelas | Peran | Atribut penting | Method penting |
|---|---|---|---|
| Pelanggan (abstrak) | Kelas induk semua pelanggan | EMOJI, NAMA, KESABARAN, DENDA_MARAH, `__sabar` (private), `maks_sabar` (protected), pesanan, sisa_pesanan | sabar(), tunggu(), kurangi_sabar(), marah(), hitung_tip() |
| Sabar, Terburu, VIP | Kelas turunan Pelanggan | Nilai KESABARAN dan DENDA_MARAH masing-masing | hitung_tip() di-override pada Terburu dan VIP |
| Kafe | Pusat logika permainan | antrean (deque), `__uang`, `__reputasi`, waktu, dilayani | uang(), reputasi(), ubah_reputasi(), selesai(), detik(), layani(menu) |
| MENU | Kamus nama menu dan harga | Nama menu sebagai kunci, harga sebagai nilai | - |
| AplikasiCapybara | Tampilan GUI, mewarisi Tk | kafe, suara, level, cache_gambar (private) | pilih_level(), mulai(), detak(), klik(), gambar(), akhir() |
| Suara | Pemutar suara opsional | `__bisu`, `__mode` | putar(), musik_mulai(), musik_berhenti(), ganti_bisu() |

### 3.2 Hubungan Antar Kelas

- **Inheritance:** Sabar, Terburu, dan VIP mewarisi Pelanggan; AplikasiCapybara mewarisi Tk dari tkinter.
- **Agregasi:** Kafe memiliki antrean berisi 0 sampai 5 Pelanggan. Pelanggan dapat meninggalkan antrean sendiri tanpa menghilangkan Kafe.
- **Asosiasi:** AplikasiCapybara mengelola satu objek Kafe dan memakai objek Suara.
- **Dependensi:** Kafe dan Pelanggan bergantung pada dictionary MENU untuk harga dan pilihan pesanan.

### 3.3 Alur Aplikasi

1. Aplikasi dibuka dan menampilkan layar pilih level (Easy, Normal, Hard).
2. Setelah level dipilih, `AplikasiCapybara.mulai()` membuat objek `Kafe` sesuai level dan memulai musik latar.
3. Setiap 1 detik, `detak()` memanggil `Kafe.detik()`: waktu berkurang, semua pelanggan menunggu, pelanggan yang kehabisan sabar pergi dan mengurangi reputasi, lalu pelanggan baru mungkin datang bila antrean belum penuh.
4. Ketika pemain mengklik tombol menu, `klik()` memanggil `Kafe.layani(menu)` yang memeriksa pesanan pelanggan paling depan.
5. Menu benar: ditandai centang; pesanan lengkap menambah uang dan mengeluarkan pelanggan. Menu salah: kesabaran pelanggan berkurang 3.
6. Setelah setiap perubahan, `gambar()` menyegarkan tampilan (jam, reputasi, uang, antrean, balon pesanan, bar kesabaran).
7. Jika waktu habis atau reputasi 0, `akhir()` menampilkan hasil dengan tombol Main Lagi dan Ganti Level.

### 3.4 Struktur Data

*Tabel 5. Struktur data yang dipakai*

| Struktur | Dipakai untuk | Alasan |
|---|---|---|
| deque | Antrean pelanggan | Mengikuti prinsip first in, first out. Pelanggan masuk dari belakang (`append`) dan dilayani dari depan (`popleft`), dan penghapusan dari depan lebih cepat daripada list. |
| dict | MENU (nama menu ke harga) | Harga dicari langsung lewat nama menu tanpa perulangan. |
| list | Daftar menu dalam satu pesanan, pesan peristiwa, dan daftar jenis pelanggan acak | Cocok untuk data berurutan yang ukurannya berubah. |

## BAB IV Penerapan Konsep OOP

### 4.1 Encapsulation

Data penting dilindungi dengan atribut private (diawali dua garis bawah) dan hanya dapat diubah lewat method yang berisi validasi. Kesabaran pelanggan, uang, dan reputasi kafe bersifat private.

```python
class Pelanggan:
    def __init__(self):
        self.__sabar = self.KESABARAN          # private

    @property
    def sabar(self):                            # getter (hanya baca)
        return self.__sabar

    def tunggu(self, detik=1):
        self.__sabar = max(0, self.__sabar - detik)   # tidak pernah di bawah 0
```

Pada kelas Kafe, uang hanya bertambah lewat `layani()`, dan reputasi hanya berubah lewat `ubah_reputasi()` yang membatasi nilainya antara 0 sampai 5. Dengan cara ini, bagian program lain tidak dapat membuat reputasi menjadi 100 atau uang menjadi negatif. Pada kelas Suara, status bisu, backend, dan cache suara juga private. Atribut protected (satu garis bawah) dipakai untuk data yang boleh diakses kelas turunan, dan method public untuk fungsi yang dipanggil dari luar kelas.

### 4.2 Inheritance

Kelas induk Pelanggan menyimpan semua yang dimiliki setiap pelanggan: kesabaran, pesanan, method `tunggu()`, `marah()`, dan `hitung_tip()`. Kelas Sabar, Terburu, dan VIP mewarisi semuanya dan hanya menuliskan perbedaannya, seperti nilai kesabaran, denda marah, dan perilaku tip. Tidak ada kode yang ditulis berulang, dan jenis pelanggan baru dapat ditambahkan dengan membuat satu kelas turunan saja.

Pewarisan juga dipakai pada tampilan: `AplikasiCapybara` mewarisi `tkinter.Tk` sehingga jendela game langsung memiliki seluruh kemampuan sebuah window.

### 4.3 Polymorphism

Polymorphism diterapkan lewat method overriding. Method `hitung_tip()` di kelas induk mengembalikan 0. Kelas Terburu dan VIP meng-override-nya, sedangkan Sabar memakai versi induk.

```python
class Terburu(Pelanggan):
    def hitung_tip(self, harga):
        return 8000 if self.sabar > self.maks_sabar / 2 else 0   # tip hanya bila cepat

class VIP(Pelanggan):
    DENDA_MARAH = 2
    def hitung_tip(self, harga):
        return harga // 2                                          # tip 50% dari harga
```

Nilai `DENDA_MARAH` juga berbeda tiap jenis. Buktinya terlihat pada kelas Kafe: method `layani()` dan `detik()` memanggil `hitung_tip()` dan memakai `DENDA_MARAH` tanpa pernah mengecek jenis pelanggan dengan percabangan if. Setiap objek menjalankan versinya sendiri.

Catatan: Python tidak memiliki method overloading bawaan seperti Java, sehingga kelompok kami memfokuskan polymorphism pada method overriding.

### 4.4 Abstraksi dan Pemisahan Tanggung Jawab

Kelas Pelanggan bersifat abstrak sebagai kerangka umum pelanggan. Kelas Kafe mengelola seluruh logika game, sedangkan AplikasiCapybara hanya mengurus tampilan. Karena terpisah, logika dapat dipakai ulang dengan tampilan berbeda, diuji tanpa GUI, dan diubah tanpa merusak tampilan. Pemutar suara juga dipisahkan di kelas Suara dengan cadangan otomatis bila backend suara tidak tersedia.

### 4.5 Ringkasan Penerapan

*Tabel 6. Ringkasan penerapan konsep OOP*

| Konsep | Implementasi | Lokasi |
|---|---|---|
| Encapsulation | `__sabar`, `__uang`, `__reputasi` private dengan getter dan method validasi | Pelanggan, Kafe, Suara |
| Inheritance | Sabar, Terburu, VIP mewarisi Pelanggan; AplikasiCapybara mewarisi Tk | Pelanggan, AplikasiCapybara |
| Polymorphism | `hitung_tip()` dan `DENDA_MARAH` berbeda tiap jenis pelanggan | Terburu, VIP |
| Abstraksi | Logika (Kafe) dipisahkan dari tampilan (AplikasiCapybara) | Seluruh aplikasi |
| Struktur data | deque untuk antrean, dict untuk menu, list untuk pesanan | Kafe, MENU |

## BAB V Penjelasan Fitur dan Cara Penggunaan

### 5.1 Fitur Utama

- Antrean pelanggan real-time, maksimal 5 orang, dan pelanggan baru datang secara acak.
- Tiga jenis pelanggan: Sabar, Terburu, dan VIP.
- Tiga level kesulitan: Easy, Normal, dan Hard.
- Pesanan 1 sampai 3 menu per pelanggan dengan tanda centang pada menu yang sudah diberikan.
- Empat menu dengan harga berbeda.
- Bar kesabaran berwarna (hijau, kuning, merah) dan ekspresi capybara yang berubah.
- Sistem tip yang berbeda tiap jenis pelanggan.
- Reputasi bintang 1 sampai 5, game berakhir bila reputasi habis.
- Timer 90 detik, papan skor (uang, reputasi, waktu), serta tombol Main Lagi dan Ganti Level.

### 5.2 Tampilan dan Aset

Tampilan memakai gambar PNG: latar kafe, balon pesanan, ikon menu, dan capybara setengah badan dengan 18 variasi (6 topi dan 3 ekspresi). Bila file gambar tidak ditemukan, game otomatis memakai gambar pixel yang digambar dari kode sehingga game tetap berjalan tanpa error.

### 5.3 Suara

*Tabel 7. Efek suara*

| Kejadian | Suara |
|---|---|
| Pelanggan baru datang | Suara aoa sesuai jenis pelanggan |
| Satu menu benar | Bunyi tik |
| Pesanan lengkap | Bunyi ding |
| Menu salah | Bunyi buzz |
| Pelanggan pergi marah | Nada turun |
| Hari selesai / reputasi habis | Jingle menang / kalah |
| Sepanjang permainan | Musik latar yang diulang |

Suara bersifat opsional dan dapat dibisukan dengan tombol speaker atau tombol **M**. Tanpa pygame, game memakai winsound (hanya efek, tanpa musik latar). Tanpa keduanya, game berjalan tanpa suara.

### 5.4 Instalasi dan Menjalankan

1. Unduh atau clone kode sumber proyek: `git clone https://github.com/alyanurin60-hash/PBO-AOA.git`
2. Pastikan Python 3 terpasang (Tkinter sudah termasuk).
3. Opsional, pasang pygame untuk musik latar: `pip install pygame`.
4. Pastikan seluruh file berada dalam satu folder: `kafe_tycoon.py`, `kafe_capybara.py`, `suara.py`, dan folder `assets`.
5. Jalankan `python kafe_capybara.py`.

### 5.5 Cara Bermain

1. Pilih level pada layar awal.
2. Lihat pesanan pelanggan paling kiri pada balon di atas kepalanya.
3. Klik tombol menu di bagian bawah sesuai pesanan sampai semua menu bercentang.
4. Perhatikan bar kesabaran dan ekspresi capybara untuk menentukan kecepatan.
5. Bertahan 90 detik tanpa kehabisan reputasi, lalu lihat pendapatan dan jumlah pelanggan.

### 5.6 Screenshot Aplikasi

![Layar pilih tingkat kesulitan](docs/screenshots/gambar-2-pilih-level.png)

*Gambar 2. Layar pilih tingkat kesulitan (Easy, Normal, Hard)*

![Awal permainan](docs/screenshots/gambar-3-awal-permainan.png)

*Gambar 3. Awal permainan: antrean pelanggan, balon pesanan, dan petunjuk melayani pelanggan paling kiri*

![VIP pergi marah](docs/screenshots/gambar-4-vip-marah.png)

*Gambar 4. Pelanggan VIP pergi marah: reputasi berkurang 2 dan hati reputasi berkurang*

![Pesanan 3 menu](docs/screenshots/gambar-5-pesanan-tiga-menu.png)

*Gambar 5. Pesanan 3 menu dengan tanda centang pada menu yang sudah diberikan (sisa: Teh dan Kue)*

![Sabar puas](docs/screenshots/gambar-6-sabar-puas.png)

*Gambar 6. Pelanggan Sabar puas: pendapatan bertambah Rp28.000*

![Menu salah](docs/screenshots/gambar-7-menu-salah.png)

*Gambar 7. Menu salah: pelanggan VIP membutuhkan Roti, kesabaran berkurang 3*

![Bar kesabaran](docs/screenshots/gambar-8-bar-kesabaran.png)

*Gambar 8. Bar kesabaran berwarna (hijau, kuning, merah) beserta keterangan jenis pelanggan*

![Sabar pergi marah](docs/screenshots/gambar-9-sabar-marah.png)

*Gambar 9. Pelanggan Sabar pergi marah: reputasi berkurang 1*

![Terburu puas](docs/screenshots/gambar-10-terburu-tip.png)

*Gambar 10. Pelanggan Terburu puas dilayani cepat: pendapatan Rp20.000 termasuk tip Rp8.000*

![Layar akhir](docs/screenshots/gambar-11-layar-akhir.png)

*Gambar 11. Layar akhir permainan saat reputasi habis, dengan tombol Main Lagi dan Ganti Level*

## BAB VI Tantangan dan Solusi

*Tabel 8. Tantangan dan solusi*

| Tantangan | Solusi |
|---|---|
| Menyeimbangkan nilai game (kesabaran, tip, jumlah menu) agar tidak terlalu mudah atau sulit | Mencoba berulang kali dan memusatkan parameter dalam pengaturan level sehingga mudah diubah |
| Timer Tkinter tidak boleh memblokir jendela | Memakai `after()` untuk menjadwalkan detak tiap 1 detik, dan `after_cancel()` saat Main Lagi atau Ganti Level agar tidak ada dua timer berjalan bersamaan |
| Menjaga kode tetap modular | Memisahkan logika game (Kafe) dari tampilan (AplikasiCapybara) |
| Pesanan multi-menu pada balon yang kecil | Mengecilkan ikon sesuai jumlah menu dan menambahkan tanda centang pada menu yang sudah diberikan |
| Tkinter hanya mendukung gambar PNG dan GIF, dan gambar sumber memiliki latar tidak transparan | Menghapus latar gambar menjadi PNG transparan, serta menyediakan gambar cadangan dari kode bila file tidak ditemukan |
| Suara tidak boleh membuat game error di laptop yang berbeda | Membuat kelas Suara berlapis: pygame, lalu winsound, lalu senyap, dengan semua kegagalan ditangani |
| Pembagian kerja dan penggabungan kode antaranggota | Membagi pekerjaan menjadi 3 bagian: pertama perencanaan (pembuatan konsep, aset, dan pembagian tugas coding), kedua pengerjaan coding sesuai tugas masing-masing, dan terakhir pengumpulan dan pengecekan dengan memanfaatkan GitHub serta diskusi untuk mengecek ulang projek AOA |

## BAB VII Penutup

### 7.1 Kesimpulan

Kafe AOA berhasil menerapkan tiga prinsip OOP. Encapsulation melalui atribut private dan method yang berisi validasi, inheritance melalui hierarki Pelanggan dengan turunan Sabar, Terburu, dan VIP, serta polymorphism melalui method `hitung_tip()` yang di-override. Struktur data deque, dict, dan list dipakai sesuai kebutuhan. Pemisahan logika dan tampilan membuat aplikasi modular dan mudah dikembangkan, dan antarmuka bergambar dengan suara menambah nilai kreativitas.

### 7.2 Rencana Pengembangan

- Menu dan upgrade kafe.
- Penyimpanan skor tertinggi (leaderboard).
- Jenis pelanggan baru.
- Contoh method overloading tiruan lewat parameter default.

## Lampiran

### Lampiran A Struktur Folder

```
.
├── kafe_tycoon.py       # logika game: Kafe, Pelanggan, Sabar, Terburu, VIP, MENU, LEVEL
├── kafe_capybara.py     # tampilan bergambar: AplikasiCapybara
├── suara.py             # pemutar suara opsional: Suara
├── assets/              # gambar PNG dan file suara WAV
└── docs/
    ├── class_diagram_kafe_aoa.png
    └── screenshots/     # gambar-2 sampai gambar-11
```

### Lampiran B Pembagian Tugas

*Tabel 9. Pembagian tugas*

| Anggota | Tugas |
|---|---|
| Muhammad Satriyo Fajar Pangestu | Perancangan bersama class diagram serta implementasi konsep enkapsulasi dan abstract class pada struktur dasar permainan. |
| Zulfa Durotun Nafisyah | Perancangan bersama class diagram, pencarian aset visual permainan serta pengembangan antarmuka grafis (UI) pada `kafe_capybara.py`. |
| Alya Nurin Fadilah | Perancangan bersama class diagram, implementasi konsep inheritance, serta integrasi sistem audio (`suara.py`) dengan logika dan tampilan permainan. |

### Lampiran C Kredit Aset

- Ikon menu: Pinterest.
- Latar, capybara, dan balon pesanan: dibuat lewat kode (Pillow) dengan bantuan AI.
- Efek suara dan musik latar: disintesis lewat kode dengan bantuan AI.
