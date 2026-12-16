# Kafe AOA 🦫☕

Game simulasi kafe bertema capybara berbasis **Python + Tkinter**, dibuat untuk Ujian Akhir Semester mata kuliah **Pemrograman Berorientasi Objek**.

Pemain menjadi pelayan kafe yang melayani antrean capybara dengan menu yang benar sebelum kesabaran mereka habis.

## Anggota Kelompok 1

| Nama | NIM |
|---|---|
| Muhammad Satriyo Fajar Pangestu | 25091397015 |
| Alya Nurin Fadilah | 25091397097 |
| Zulfa Durotun Nafisyah | 25091397051 |

Program Studi D4 Manajemen Informatika, Fakultas Vokasi, Universitas Negeri Surabaya.

## Deskripsi

Satu hari permainan berlangsung 90 detik. Pelanggan datang secara acak dan mengantre (maksimal 5 orang). Pemain harus melayani pelanggan paling depan dengan menu yang sesuai pesanannya. Hasil akhir berupa pendapatan dan jumlah pelanggan yang dilayani.

**Tujuan pengembangan**
- Menerapkan konsep OOP dalam proyek nyata berupa game.
- Menggunakan struktur data `deque` dan `dict`.
- Membuat aplikasi desktop dengan antarmuka grafis (GUI) menggunakan Tkinter.

## Fitur

- Antrean pelanggan real-time, maksimal 5 orang, pelanggan baru datang secara acak
- Tiga jenis pelanggan: Sabar, Terburu, dan VIP
- Pilihan level: Easy, Normal, dan Hard
- Satu pelanggan dapat memesan 1 sampai 3 menu; menu yang sudah diberikan diberi tanda centang
- Empat menu dengan harga berbeda: Kopi Rp15.000, Teh Rp10.000, Roti Rp12.000, Kue Rp18.000
- Bar kesabaran berwarna (hijau, kuning, merah) di setiap pelanggan, dan ekspresi capybara berubah mengikuti kesabarannya
- Sistem tip yang berbeda tiap jenis pelanggan
- Reputasi bintang 1 sampai 5; game berakhir jika reputasi habis
- Timer 90 detik, papan skor (uang, reputasi, waktu), dan tombol Main Lagi / Ganti Level
- Efek suara, suara "aoa" tiap capybara baru, dan musik latar (opsional)

## Cara Bermain dan Aturan

1. Lihat pesanan pelanggan paling kiri, lalu klik menu yang sesuai.
2. **Menu benar:** menu diberi tanda centang. Jika seluruh pesanan lengkap, pelanggan puas, uang bertambah (harga + tip), dan pelanggan keluar dari antrean.
3. **Menu salah:** kesabaran pelanggan berkurang 3.
4. **Kesabaran habis:** pelanggan pergi marah dan reputasi turun (VIP turun 2, lainnya 1).
5. **Game selesai** saat waktu habis atau reputasi 0.

## Jenis Pelanggan

| Jenis | Kesabaran | Tip | Denda marah |
|---|---|---|---|
| Sabar | 22 detik | Tidak ada | 1 bintang |
| Terburu | 10 detik | Rp8.000 jika dilayani cepat (sisa kesabaran di atas 50%) | 1 bintang |
| VIP | 14 detik | 50% dari harga | 2 bintang |

Nilai di atas adalah nilai dasar. Level memengaruhi lamanya kesabaran dan jumlah menu per pesanan.

| Level | Keterangan |
|---|---|
| Easy | Pesanan 1-2 menu, kesabaran lebih lama |
| Normal | Pesanan 1-3 menu, sesuai aturan dasar |
| Hard | Pesanan sampai 3 menu, kesabaran cepat habis dan acak |

## Penerapan Konsep OOP

**Encapsulation**
Kesabaran pelanggan, uang, dan reputasi kafe bersifat private (`__`) dan diakses lewat property atau method yang berisi validasi. Contohnya kesabaran tidak pernah kurang dari 0, dan reputasi dibatasi antara 0 sampai 5. Pada `suara.py`, status bisu, backend, dan cache suara juga private.

**Inheritance**
`Sabar`, `Terburu`, dan `VIP` mewarisi kelas induk `Pelanggan`. `AplikasiCapybara` mewarisi `tkinter.Tk`.

**Polymorphism**
`hitung_tip()` di-override berbeda tiap jenis pelanggan, dan `DENDA_MARAH` juga berbeda. Kelas `Kafe` memanggil method yang sama tanpa pernah mengecek jenis pelanggan dengan `if`.

**Abstraksi**
Kelas `Kafe` mengelola logika game, sedangkan `AplikasiCapybara` hanya mengurus tampilan. Karena itu logika dapat dipakai ulang dengan tampilan yang berbeda. Pemutar suara juga dipisahkan di kelas `Suara`, dengan cadangan otomatis bila backend suara tidak tersedia.

## Struktur Data

- **`deque`** untuk antrean pelanggan: pelanggan masuk dari belakang (`append`) dan dilayani dari depan (`popleft`).
- **`dict`** untuk menu dan harga: `MENU = {nama: harga}`.
- **`list`** untuk pesan event, daftar menu dalam satu pesanan, dan daftar jenis pelanggan acak.

## Class Diagram

```mermaid
classDiagram
    direction TB
    class Tk {
        <<tkinter>>
    }
    class AplikasiCapybara {
        +kafe : Kafe
        +suara : Suara
        +pilih_level()
        +mulai(level)
        +detak()
        +klik(menu)
        +gambar()
        +akhir()
    }
    class Kafe {
        +antrean : deque
        -__uang : int
        -__reputasi : int
        +waktu : int
        +dilayani : int
        +detik() list
        +layani(menu) str
        +ubah_reputasi(n)
        +selesai() bool
    }
    class Pelanggan {
        <<abstract>>
        +NAMA
        +KESABARAN
        +DENDA_MARAH
        -__sabar : int
        +maks_sabar : int
        +pesanan : list
        +sisa_pesanan : list
        +tunggu(detik)
        +kurangi_sabar(n)
        +marah() bool
        +hitung_tip(harga) int
    }
    class Sabar
    class Terburu
    class VIP
    class MENU {
        <<dict>>
        nama menu : harga
    }
    class Suara {
        -__bisu : bool
        +putar(nama)
        +musik_mulai()
        +musik_berhenti()
        +ganti_bisu() bool
    }
    Tk <|-- AplikasiCapybara
    Pelanggan <|-- Sabar
    Pelanggan <|-- Terburu
    Pelanggan <|-- VIP
    AplikasiCapybara "1" --> "1" Kafe : mengelola
    AplikasiCapybara ..> Suara : memakai
    Kafe "1" o-- "0..5" Pelanggan : antrean
    Kafe ..> MENU
    Pelanggan ..> MENU : memilih pesanan
```

## Teknologi

- Python 3
- Tkinter (GUI, bawaan Python)
- `collections.deque` dan modul `random`
- `pygame` (opsional, untuk musik latar dan efek suara bersamaan)

## Struktur Folder

```
.
├── kafe_tycoon.py       # logika game (Kafe, Pelanggan, Sabar, Terburu, VIP, MENU, LEVEL)
├── kafe_capybara.py     # tampilan bergambar (AplikasiCapybara)
├── suara.py             # pemutar suara (opsional)
└── assets/
    ├── latar.png, bubble.png, bubble_depan.png
    ├── ikon_kopi.png, ikon_teh.png, ikon_roti.png, ikon_kue.png
    ├── capy_<Jenis>_<varian>_<ekspresi>.png
    └── sfx_*.wav, aoa_*.wav, bgm.wav
```

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang (Tkinter sudah termasuk).
2. (Opsional) Pasang pygame untuk musik latar: `pip install pygame`
3. Jalankan:

```bash
python kafe_capybara.py
```

Kontrol: klik tombol menu dengan mouse. Tekan **M** atau klik ikon speaker untuk membisukan suara.

Bila gambar atau file suara tidak ditemukan, game tetap berjalan dengan gambar sederhana dan tanpa suara.

## Rencana Pengembangan

- Menu dan upgrade kafe
- Penyimpanan skor tertinggi
- Jenis pelanggan baru

## Kredit Aset

- Ikon menu: [isi sumber dan lisensi]
- Latar, capybara, dan balon pesanan: dibuat lewat kode (Pillow) dengan bantuan AI
- Efek suara, suara "aoa", dan musik latar: disintesis lewat kode dengan bantuan AI

## Lisensi

[isi lisensi, misalnya MIT, atau tulis "Untuk keperluan tugas kuliah"]
