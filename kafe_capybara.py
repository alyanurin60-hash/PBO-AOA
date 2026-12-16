"""kafe_capybara.py - Tampilan capybara pixel-art untuk Kafe Tycoon.

Logika game dipakai ulang dari kafe_tycoon.py (Kafe, Pelanggan [abstrak], Sabar, Terburu, VIP, MENU, LEVEL).
File ini hanya mengganti tampilan (kelas Aplikasi) -> bukti logika & tampilan terpisah.

Ada layar pilih level (Easy / Normal / Hard). Satu pelanggan bisa memesan 1-3 menu sekaligus:
semua menu di balon harus diberikan (urutan bebas); menu yang sudah diberikan diberi tanda centang.
Semua gambar digambar dari kode (pixel art), jadi tidak butuh file aset.

Tampilan memakai gambar PNG di folder assets/ (latar, balon, ikon, capybara setengah badan).
Kalau PNG tidak ditemukan, otomatis memakai gambar pixel yang digambar dari kode.

Tiap jenis pelanggan = capybara dengan topi berbeda (ada 2 varian per jenis):
Sabar   : tunas / bunga
Terburu : jeruk / tomat
VIP     : mahkota / topi tinggi
Ekspresi berubah mengikuti sisa kesabaran: tenang -> gelisah -> marah.
"""
import os
import random
import tkinter as tk

from kafe_tycoon import Kafe, MENU, DURASI_HARI, LEVEL   # logika game

# ======================= ENGINE SPRITE (pixel art dari kode) =======================
W, H = 20, 17
PALET = {
    "o": "#3B2418", "b": "#C98A4B", "l": "#E8BB7E", "d": "#5A3A22", "k": "#E8A084", "r": "#D9534F",
    "s": "#8EC9F0", "Y": "#F2C230", "y": "#C99A1E", "g": "#6BBF59", "G": "#2F7A3A", "O": "#F28C28",
    "q": "#C66A12", "T": "#D93B3B", "K": "#2A2A33", "R": "#E0584F", "w": "#FFF6E0", "P": "#F2A7C3",
    "W": "#F5EBDD", "D": "#6B3F24", "A": "#D98B2B", "L": "#CFE8F2", "B": "#D9A25A", "C": "#F6E3C5",
    "S": "#E9E6E0", "t": "#E9C98F", "z": "#9A9288",
}
TOPI = {"Sabar": ["tunas", "bunga"], "Terburu": ["jeruk", "tomat"], "VIP": ["mahkota", "topi"]}


def _rect(g, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[(x, y)] = c


def _px(g, c, *titik):
    for t in titik:
        g[t] = c


def _kepala(g, mood):
    _rect(g, 2, 5, 17, 15, "o")
    _rect(g, 3, 6, 16, 14, "b")
    g.pop((2, 15)); g.pop((17, 15))                       # sudut bawah dibulatkan
    _px(g, "o", (3, 14), (16, 14))
    _px(g, "o", (3, 3), (4, 3), (2, 4), (5, 4), (16, 3), (15, 3), (17, 4), (14, 4))     # telinga
    _px(g, "b", (3, 4), (4, 4), (3, 5), (4, 5), (16, 4), (15, 4), (16, 5), (15, 5))
    _px(g, "l", (8, 6), (9, 6), (10, 6), (11, 6))
    _rect(g, 5, 11, 14, 14, "l")                          # moncong
    _rect(g, 8, 11, 11, 12, "d")                          # hidung
    _px(g, "o", (9, 13), (10, 13))
    if mood == "tenang":
        _px(g, "o", (6, 9), (7, 9), (12, 9), (13, 9))
        _px(g, "k", (4, 10), (5, 10), (14, 10), (15, 10))
    elif mood == "gelisah":
        _px(g, "o", (7, 8), (7, 9), (12, 8), (12, 9))
        _px(g, "s", (16, 8), (16, 9))                     # keringat
        _px(g, "k", (4, 10), (5, 10), (14, 10), (15, 10))
    else:                                                 # marah
        _px(g, "o", (7, 9), (12, 9), (6, 8), (5, 7), (13, 8), (14, 7), (8, 14), (11, 14))
        _px(g, "r", (4, 10), (5, 10), (14, 10), (15, 10))


def _buah(g, badan, bayang, daun):
    _rect(g, 7, 2, 12, 4, badan)
    g.pop((7, 2)); g.pop((12, 2))
    _rect(g, 8, 4, 11, 4, bayang)
    _px(g, daun, (9, 1), (10, 1), (8, 2))


def _topi(g, nama):
    if nama == "tunas":
        _px(g, "g", (7, 2), (8, 2), (11, 2), (12, 2), (8, 3), (9, 3), (10, 3), (11, 3))
        _px(g, "G", (9, 4), (10, 4))
    elif nama == "bunga":
        _px(g, "w", (9, 2), (10, 2), (8, 3), (11, 3), (9, 4), (10, 4))
        _px(g, "Y", (9, 3), (10, 3))
    elif nama == "jeruk":
        _buah(g, "O", "q", "g")
    elif nama == "tomat":
        _buah(g, "T", "r", "g")
    elif nama == "mahkota":
        _px(g, "Y", (6, 2), (9, 2), (10, 2), (13, 2))
        _rect(g, 6, 3, 13, 3, "Y"); _rect(g, 6, 4, 13, 4, "y")
        _px(g, "R", (9, 3), (10, 3))
    else:                                                 # topi tinggi
        _rect(g, 7, 1, 12, 3, "K"); _rect(g, 7, 3, 12, 3, "R"); _rect(g, 5, 4, 14, 4, "K")


def _garis_tepi(g, w, h):
    baru = {}
    for (x, y), c in g.items():
        if c == "o":
            continue
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in g and 0 <= n[0] < w and 0 <= n[1] < h:
                baru[n] = "o"
    g.update(baru)


def buat_sprite(jenis, varian, mood):
    """Satu capybara: kepala (sesuai mood) + topi sesuai jenis & varian."""
    g = {}
    _kepala(g, mood)
    _topi(g, TOPI[jenis][varian % 2])
    _garis_tepi(g, W, H)
    return g


def buat_ikon(nama):
    """Ikon menu 10x10."""
    g = {}
    if nama == "kopi":
        _rect(g, 2, 4, 6, 7, "W"); _rect(g, 2, 4, 6, 4, "D"); _px(g, "W", (7, 5), (7, 6))
        _rect(g, 1, 8, 7, 8, "t")
    elif nama == "teh":
        _rect(g, 2, 3, 6, 8, "L"); _rect(g, 3, 4, 5, 8, "A"); _px(g, "R", (5, 1), (5, 2), (4, 1))
    elif nama == "roti":
        _rect(g, 1, 4, 8, 8, "B"); _rect(g, 2, 3, 7, 3, "B"); _px(g, "q", (3, 4), (5, 4), (7, 4), (4, 6))
    elif nama == "kue":
        _rect(g, 1, 5, 8, 8, "C"); _rect(g, 1, 6, 8, 6, "P"); _rect(g, 1, 8, 8, 8, "D")
        _px(g, "T", (4, 3), (5, 3), (4, 4), (5, 4)); _px(g, "g", (4, 2))
    else:
        _rect(g, 2, 2, 7, 7, "W")
    g = {(x + 1, y + 1): c for (x, y), c in g.items()}
    _garis_tepi(g, 10, 10)
    if nama == "kopi":                                    # uap digambar setelah garis tepi
        _px(g, "z", (4, 0), (5, 1), (4, 2), (6, 0), (7, 1))
    return g


def ke_photoimage(grid, w, h, zoom):
    img = tk.PhotoImage(width=w * zoom, height=h * zoom)   # awalnya transparan
    for (x, y), c in grid.items():
        img.put(PALET[c], to=(x * zoom, y * zoom, (x + 1) * zoom, (y + 1) * zoom))
    return img


def rupiah(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


def nama_menu(kunci):
    return kunci.split(" ", 1)[1] if " " in kunci else kunci     # "☕ Kopi" -> "Kopi"


# ======================= TAMPILAN =======================
class AplikasiCapybara(tk.Tk):
    LB, TG = 800, 540
    KAYU, KRIM, TINTA = "#8A5A3C", "#FFF6E9", "#3B2418"
    FOLDER = os.path.dirname(os.path.abspath(__file__))
    ASET = os.path.join(FOLDER, "assets")
    X0, JARAK, Y_TUBUH = 128, 138, 414          # posisi antrean (capybara bersandar di meja)
    # ikon di dalam balon: makin banyak menu, makin kecil. (zoom, subsample) dan posisi relatif ke tengah balon
    SKALA_IKON = {1: (1, 1), 2: (2, 3), 3: (1, 2)}
    POSISI_IKON = {1: [(0, 0)], 2: [(-20, 0), (20, 0)], 3: [(-16, -13), (16, -13), (0, 18)]}
    INFO_LEVEL = {"Easy": "Pesanan 1-2 menu  ·  sabar lebih lama",
        "Normal": "Pesanan 1-3 menu  ·  sesuai aturan",
        "Hard": "Pesanan sampai 3 menu  ·  sabar cepat habis & acak"}

    def __init__(self):
        super().__init__()
        self.title("Kafe Capybara")
        self.resizable(False, False)
        self.c = tk.Canvas(self, width=self.LB, height=self.TG, highlightthickness=0, bg="#C98B7B")
        self.c.pack()
        self.cache, self.varian, self.tombol = {}, {}, []
        self.kafe, self.level, self.job = None, "Normal", None
        self.gambar_latar()
        self.buat_tombol()
        self.pilih_level()

    # ---------- cari file PNG ----------
    def muat_png(self, nama_file):
        """Cari di folder assets/ lalu di folder yang sama dengan file ini. None bila tidak ada."""
        for folder in (self.ASET, self.FOLDER):
            try:
                return tk.PhotoImage(file=os.path.join(folder, nama_file))
            except (tk.TclError, FileNotFoundError):
                continue
        return None

    def gambar_png(self, nama_file):
        if nama_file not in self.cache:
            self.cache[nama_file] = self.muat_png(nama_file)
        return self.cache[nama_file]

    def ikon(self, nama):
        kunci = ("ikon", nama)
        if kunci not in self.cache:
            self.cache[kunci] = self.muat_png(f"ikon_{nama}.png") or ke_photoimage(buat_ikon(nama), 10, 10, 4)
        return self.cache[kunci]

    def ikon_kecil(self, nama, jumlah):
        """Ikon menu diperkecil sesuai jumlah menu dalam satu pesanan (1 menu = ukuran penuh)."""
        zoom, bagi = self.SKALA_IKON[jumlah]
        if (zoom, bagi) == (1, 1):
            return self.ikon(nama)
        kunci = ("ikon", nama, jumlah)
        if kunci not in self.cache:
            img = self.ikon(nama)
            self.cache[kunci] = (img.zoom(zoom) if zoom > 1 else img).subsample(bagi)
        return self.cache[kunci]

    def sprite(self, p):
        """capy_<Jenis>_<varian>_<mood>.png bila ada; kalau tidak, capybara pixel dari kode."""
        rasio = p.sabar / p.maks_sabar
        mood = "tenang" if rasio > 0.5 else "gelisah" if rasio > 0.25 else "marah"
        kunci = (p.NAMA, self.varian[p], mood)
        if kunci not in self.cache:
            self.cache[kunci] = (self.muat_png(f"capy_{p.NAMA}_{self.varian[p]}_{mood}.png")
                or ke_photoimage(buat_sprite(p.NAMA, self.varian[p], mood), W, H, 5))
        return self.cache[kunci]

    # ---------- latar (digambar sekali) ----------
    def gambar_latar(self):
        c = self.c
        latar = self.gambar_png("latar.png")
        if latar:
            c.create_image(0, 0, image=latar, anchor="nw")
        else:                                                    # cadangan sederhana bila latar.png tidak ada
            c.create_rectangle(12, 12, 262, 122, fill=self.KRIM, outline=self.KAYU, width=4)
            c.create_rectangle(266, 18, 524, 124, fill="#6B4430", width=0)
            for x0, y0 in ((274, 26), (398, 26), (274, 74), (398, 74)):
                c.create_rectangle(x0, y0, x0 + 116, y0 + 44, fill="#BFE3F0", width=0)
            c.create_rectangle(556, 14, 784, 134, fill="#2F3B35", outline=self.KAYU, width=6)
            c.create_rectangle(0, 398, self.LB, 426, fill="#B07A52", width=0)
            c.create_rectangle(0, 426, self.LB, self.TG, fill=self.KAYU, width=0)
        c.create_text(670, 34, text="MENU", fill="#F5EBDD", font=("Segoe UI", 13, "bold"))
        for i, (k, harga) in enumerate(MENU.items()):
            c.create_text(585, 58 + i * 19, text=nama_menu(k), anchor="w", fill="#F5EBDD", font=("Segoe UI", 11))
            c.create_text(757, 58 + i * 19, text=rupiah(harga), anchor="e", fill="#F5EBDD", font=("Segoe UI", 11))

    def buat_tombol(self):
        for i, (k, harga) in enumerate(MENU.items()):
            nama = nama_menu(k)
            b = tk.Button(self, image=self.ikon(nama.lower()), text=f" {nama}\n {rupiah(harga)}", compound="left",
                bg="#F5E1C0", fg=self.TINTA, activebackground="#EBCB9A", relief="flat",
                font=("Segoe UI", 11, "bold"), command=lambda m=k: self.klik(m))
            self.c.create_window(125 + i * 183, 494, window=b, width=170, height=66)
            self.tombol.append(b)

    # ---------- alur game (memakai logika Kafe) ----------
    def batal_detak(self):
        if self.job:
            self.after_cancel(self.job)
            self.job = None

    def pilih_level(self):
        """Layar pilih tingkat kesulitan (muncul saat game dibuka dan lewat tombol Ganti Level)."""
        self.batal_detak()
        self.kafe = None
        c = self.c
        c.delete("dinamis"); c.delete("akhir"); c.delete("level")
        for b in self.tombol:
            b.config(state="disabled")
        c.create_rectangle(150, 100, 650, 400, fill="#2A1A12", outline="#E0A21B", width=3, tags="level")
        c.create_text(400, 140, text="Kafe Capybara", fill="#FFF6E9", font=("Segoe UI", 24, "bold"), tags="level")
        c.create_text(400, 175, text="Pilih tingkat kesulitan", fill="#F5E1C0", font=("Segoe UI", 12), tags="level")
        for i, nama in enumerate(LEVEL):
            b = tk.Button(self, text=f"{nama}\n{self.INFO_LEVEL[nama]}", bg="#F5E1C0", fg=self.TINTA,
                activebackground="#EBCB9A", relief="flat", font=("Segoe UI", 11, "bold"),
                command=lambda n=nama: self.mulai(n))
            c.create_window(400, 230 + i * 62, window=b, width=400, height=52, tags="level")

    def mulai(self, level=None):
        self.batal_detak()
        if level:
            self.level = level
        self.kafe = Kafe(LEVEL[self.level])
        self.varian = {}
        self.pesan = "Layani pelanggan paling kiri!"
        self.c.delete("akhir"); self.c.delete("level")
        for b in self.tombol:
            b.config(state="normal")
        self.gambar()
        self.job = self.after(1000, self.detak)

    def detak(self):
        pesan = self.kafe.detik()
        if pesan:
            self.pesan = pesan[-1]
        self.gambar()
        if self.kafe.selesai():
            self.job = None
            self.akhir()
        else:
            self.job = self.after(1000, self.detak)

    def klik(self, menu):
        if self.kafe and not self.kafe.selesai():
            self.pesan = self.kafe.layani(menu)
            self.gambar()

    # ---------- gambar tiap detik ----------
    def gambar(self):
        c, k, d = self.c, self.kafe, "dinamis"
        c.delete(d)
        # panel kiri atas: jam sisa waktu, hati reputasi, uang
        c.create_oval(24, 30, 88, 94, fill=self.KRIM, outline=self.KAYU, width=4, tags=d)
        c.create_arc(30, 36, 82, 88, start=90, extent=-360 * max(k.waktu, 0) / DURASI_HARI + 0.01,
            fill="#E8A04A", outline="", tags=d)
        c.create_text(56, 106, text=f"{max(k.waktu, 0)} dtk", fill=self.TINTA, font=("Segoe UI", 10, "bold"), tags=d)
        for i in range(5):
            c.create_text(122 + i * 26, 44, text="♥", font=("Segoe UI Symbol", 21), tags=d,
                fill="#D9534F" if i < k.reputasi else "#C9B3A8")
        c.create_text(108, 76, text=rupiah(k.uang), anchor="w", fill=self.TINTA, font=("Segoe UI", 16, "bold"), tags=d)
        c.create_text(108, 99, text=f"Dilayani: {k.dilayani}", anchor="w", fill=self.TINTA, font=("Segoe UI", 11), tags=d)
        c.create_text(252, 99, text=self.level, anchor="e", fill=self.KAYU, font=("Segoe UI", 10, "bold"), tags=d)
        # pesan
        c.create_rectangle(170, 138, 630, 162, fill=self.KRIM, outline=self.KAYU, width=2, tags=d)
        c.create_text(400, 150, text=self.pesan, fill=self.TINTA, font=("Segoe UI", 11, "bold"), tags=d)
        # antrean capybara
        antre = list(k.antrean)
        for p in antre:
            self.varian.setdefault(p, random.randrange(2))
        self.varian = {p: v for p, v in self.varian.items() if p in antre}
        for i, p in enumerate(antre):
            x = self.X0 + i * self.JARAK
            balon = self.gambar_png("bubble_depan.png" if i == 0 else "bubble.png")
            if balon:
                c.create_image(x, 168, image=balon, anchor="n", tags=d)
            else:
                c.create_rectangle(x - 48, 168, x + 48, 240, fill=self.KRIM, width=3, tags=d,
                    outline="#E0A21B" if i == 0 else self.KAYU)
                c.create_polygon(x - 8, 240, x + 8, 240, x, 252, fill=self.KRIM, outline=self.KAYU, tags=d)
            self.gambar_pesanan(p, x)
            c.create_image(x, self.Y_TUBUH, image=self.sprite(p), anchor="s", tags=d)
            rasio = max(p.sabar, 0) / p.maks_sabar
            c.create_rectangle(x - 40, 430, x + 40, 438, fill="#3B2418", width=0, tags=d)
            c.create_rectangle(x - 40, 430, x - 40 + 80 * rasio, 438, width=0, tags=d,
                fill="#3BA55D" if rasio > 0.5 else "#E0A21B" if rasio > 0.25 else "#D9534F")
            c.create_text(x, 450, text=p.NAMA, fill=self.KRIM, font=("Segoe UI", 10, "bold"), tags=d)

    def gambar_pesanan(self, p, x):
        """Ikon semua menu pesanan di dalam balon; menu yang sudah diberikan diberi tanda centang."""
        c, d = self.c, "dinamis"
        n = len(p.pesanan)
        for menu, (dx, dy) in zip(p.pesanan, self.POSISI_IKON[n]):
            cx, cy = x + dx, 204 + dy
            c.create_image(cx, cy, image=self.ikon_kecil(nama_menu(menu).lower(), n), tags=d)
            if menu not in p.sisa_pesanan:
                r = 11 if n > 1 else 16
                c.create_oval(cx - r, cy - r, cx + r, cy + r, fill="#EAF7EA", outline="#2F9E44", width=2, tags=d)
                c.create_text(cx, cy, text="✓", fill="#2F9E44", font=("Segoe UI Symbol", 12 if n > 1 else 18, "bold"), tags=d)

    def akhir(self):
        k, c = self.kafe, self.c
        for b in self.tombol:
            b.config(state="disabled")
        sebab = "Reputasi habis!" if k.reputasi <= 0 else "Hari selesai!"
        c.create_rectangle(120, 180, 680, 360, fill="#2A1A12", outline="#E0A21B", width=3, tags="akhir")
        c.create_text(400, 218, text=sebab, fill="#FFF6E9", font=("Segoe UI", 24, "bold"), tags="akhir")
        c.create_text(400, 252, text=f"Level {self.level}", fill="#E0A21B", font=("Segoe UI", 11, "bold"), tags="akhir")
        c.create_text(400, 283, fill="#F5E1C0", font=("Segoe UI", 14), tags="akhir",
                    text=f"Pendapatan {rupiah(k.uang)}  ·  {k.dilayani} pelanggan dilayani")
        b1 = tk.Button(self, text="Main Lagi", bg="#E0A21B", fg=self.TINTA, relief="flat",
                    font=("Segoe UI", 13, "bold"), command=self.mulai)
        b2 = tk.Button(self, text="Ganti Level", bg="#F5E1C0", fg=self.TINTA, relief="flat",
                    font=("Segoe UI", 13, "bold"), command=self.pilih_level)
        c.create_window(320, 328, window=b1, width=150, height=40, tags="akhir")
        c.create_window(490, 328, window=b2, width=150, height=40, tags="akhir")


if __name__ == "__main__":
    AplikasiCapybara().mainloop()
