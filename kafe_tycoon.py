"""kafe_tycoon.py - Kafe Tycoon (Tkinter) + tingkat kesulitan & abstraksi.

Layani pelanggan paling depan dengan menu yang BENAR sebelum kesabarannya habis!
Satu pelanggan bisa memesan beberapa menu sekaligus (kombinasi), boleh dilayani urutan apa saja.

Abstraction   : Pelanggan = kelas abstrak (ABC). Tidak bisa dibuat langsung, dan tiap jenis
                WAJIB mengisi NAMA, KESABARAN, DENDA_MARAH, dan hitung_tip()
Encapsulation : kesabaran pelanggan, sisa pesanan, reputasi & uang kafe private
Inheritance   : Pelanggan -> Sabar / Terburu / VIP
Polymorphism  : hitung_tip() dan DENDA_MARAH berbeda tiap jenis pelanggan
Struktur data : deque (antrean), dict (menu & harga, daftar level)

Tingkat kesulitan (Easy / Normal / Hard) hanya mengubah angka di kelas Kesulitan:
jumlah menu per pesanan, kecepatan & variasi kesabaran, laju pelanggan datang, denda salah klik.
Normal memakai durasi kesabaran dari PDF: Sabar 22 dtk, Terburu 10 dtk, VIP 14 dtk.
"""
import random
import tkinter as tk
from abc import ABC, abstractmethod
from collections import deque
from dataclasses import dataclass

BG, CARD, GOLD, TEKS, REDUP = "#15131F", "#2A2540", "#D9A21B", "#F1F0F6", "#8A869A"
MENU = {"☕ Kopi": 15000, "🍵 Teh": 10000, "🥐 Roti": 12000, "🍰 Kue": 18000}   # dict menu -> harga
DURASI_HARI = 90
MAKS_ANTREAN = 5


def nama_menu(kunci):
    return kunci.split(" ", 1)[1] if " " in kunci else kunci          # "☕ Kopi" -> "Kopi"


def rupiah(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


# ======================= TINGKAT KESULITAN =======================
@dataclass(frozen=True)
class Kesulitan:
    """Satu paket pengaturan level. frozen = tidak bisa diubah saat game berjalan."""
    nama: str
    pengali_sabar: float        # 1.0 = durasi PDF; >1 lebih lama (lebih mudah), <1 lebih cepat habis
    variasi: float              # kesabaran tiap pelanggan diacak +/- sekian persen (0.15 = +/-15%)
    bobot_item: tuple           # peluang pesanan berisi 1, 2, atau 3 menu
    peluang_datang: float       # peluang ada pelanggan baru tiap detik
    peluang_rombongan: float    # peluang 2 pelanggan datang sekaligus (kacau)
    penalti_salah: int          # kesabaran berkurang berapa detik bila klik menu yang salah

    def sabar_awal(self, dasar):
        """Kesabaran awal satu pelanggan: durasi dasar x pengali level x acak variasi."""
        faktor = self.pengali_sabar * random.uniform(1 - self.variasi, 1 + self.variasi)
        return max(3, round(dasar * faktor))

    def acak_jumlah_item(self):
        return random.choices((1, 2, 3), weights=self.bobot_item)[0]


LEVEL = {                                                           # dict nama level -> pengaturan
    "Easy":   Kesulitan("Easy",   1.5, 0.05, (70, 30, 0), 0.30, 0.00, 3),
    "Normal": Kesulitan("Normal", 1.0, 0.15, (50, 40, 10), 0.45, 0.00, 3),
    "Hard":   Kesulitan("Hard",   0.75, 0.30, (20, 40, 40), 0.50, 0.10, 4),
}


# ======================= PELANGGAN =======================
class Pelanggan(ABC):
    """Kelas ABSTRAK. Pelanggan() langsung -> TypeError; hanya turunannya yang bisa dibuat."""
    EMOJI = "🙂"

    # --- ciri wajib tiap jenis (abstract property: subclass cukup isi sebagai atribut kelas) ---
    @property
    @abstractmethod
    def NAMA(self): ...

    @property
    @abstractmethod
    def KESABARAN(self): ...            # detik, pada level Normal

    @property
    @abstractmethod
    def DENDA_MARAH(self): ...          # reputasi yang hilang bila pergi marah

    @abstractmethod
    def hitung_tip(self, harga):        # aturan tip: WAJIB diisi tiap jenis
        ...

    def __init__(self, kesulitan=LEVEL["Normal"], jumlah_item=1):
        self.__maks_sabar = kesulitan.sabar_awal(self.KESABARAN)       # private
        self.__sabar = self.__maks_sabar                               # private
        self.__pesanan = tuple(random.sample(list(MENU), min(jumlah_item, len(MENU))))
        self.__sisa = list(self.__pesanan)                             # menu yang belum diberikan

    @property
    def sabar(self): return self.__sabar

    @property
    def maks_sabar(self): return self.__maks_sabar

    @property
    def pesanan(self): return self.__pesanan                           # semua menu yang dipesan

    @property
    def sisa_pesanan(self): return tuple(self.__sisa)                  # yang belum diberikan

    def tunggu(self, detik=1):
        self.__sabar = max(0, self.__sabar - detik)

    def kurangi_sabar(self, n):                                        # dipakai saat menu salah
        self.tunggu(n)

    def marah(self): return self.__sabar <= 0

    def terima(self, menu):
        """True bila menu ini memang masih dipesan (urutan bebas)."""
        if menu in self.__sisa:
            self.__sisa.remove(menu)
            return True
        return False

    def lengkap(self): return not self.__sisa

    def total_harga(self): return sum(MENU[m] for m in self.__pesanan)


class Sabar(Pelanggan):
    NAMA, KESABARAN, DENDA_MARAH, EMOJI = "Sabar", 22, 1, "😊"

    def hitung_tip(self, harga): return 0                              # tidak memberi tip


class Terburu(Pelanggan):
    NAMA, KESABARAN, DENDA_MARAH, EMOJI = "Terburu", 10, 1, "😤"

    def hitung_tip(self, harga):                                       # tip bila dilayani cepat
        return 8000 if self.sabar > self.maks_sabar / 2 else 0


class VIP(Pelanggan):
    NAMA, KESABARAN, DENDA_MARAH, EMOJI = "VIP", 14, 2, "🤵"

    def hitung_tip(self, harga): return harga // 2                     # tip 50%, tapi marahnya mahal


# ======================= KAFE =======================
class Kafe:
    def __init__(self, kesulitan=None):
        self.kesulitan = kesulitan or LEVEL["Normal"]
        self.antrean = deque()                             # deque: masuk belakang, layani depan
        self.__uang = 0
        self.__reputasi = 5
        self.waktu = DURASI_HARI
        self.dilayani = 0

    @property
    def uang(self): return self.__uang

    @property
    def reputasi(self): return self.__reputasi

    def ubah_reputasi(self, n):
        self.__reputasi = max(0, min(5, self.__reputasi + n))

    def selesai(self): return self.waktu <= 0 or self.__reputasi <= 0

    def _pelanggan_baru(self):
        jenis = random.choice([Sabar, Sabar, Terburu, VIP])
        return jenis(self.kesulitan, self.kesulitan.acak_jumlah_item())

    def detik(self):
        """Satu detik berlalu: waktu berkurang, pelanggan menunggu, pelanggan baru datang."""
        if self.selesai():
            return []
        self.waktu -= 1
        pesan = []
        for p in list(self.antrean):
            p.tunggu()
            if p.marah():
                self.antrean.remove(p)
                self.ubah_reputasi(-p.DENDA_MARAH)
                pesan.append(f"😡 {p.NAMA} pergi marah! Reputasi -{p.DENDA_MARAH}")
        datang = 0
        if random.random() < self.kesulitan.peluang_datang:
            datang = 2 if random.random() < self.kesulitan.peluang_rombongan else 1
        for _ in range(datang):
            if len(self.antrean) < MAKS_ANTREAN:
                self.antrean.append(self._pelanggan_baru())
        return pesan

    def layani(self, menu):
        if not self.antrean:
            return "Belum ada pelanggan"
        p = self.antrean[0]
        if not p.terima(menu):                             # menu tidak ada di sisa pesanan
            n = self.kesulitan.penalti_salah
            p.kurangi_sabar(n)
            butuh = " + ".join(nama_menu(m) for m in p.sisa_pesanan)
            return f"❌ Salah! {p.NAMA} butuh {butuh} (kesabaran -{n})"
        if not p.lengkap():                                # menu benar, tapi pesanan belum selesai
            sisa = " + ".join(nama_menu(m) for m in p.sisa_pesanan)
            return f"👍 {nama_menu(menu)} masuk! Sisa: {sisa}"
        self.antrean.popleft()
        harga = p.total_harga()
        tip = p.hitung_tip(harga)                          # polymorphism
        self.__uang += harga + tip
        self.dilayani += 1
        return f"✅ {p.NAMA} puas! +{rupiah(harga + tip)}" + (f" (tip {rupiah(tip)})" if tip else "")


# ======================= TAMPILAN EMOJI (versi sederhana) =======================
class Aplikasi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kafe Tycoon")
        self.configure(bg=BG)
        self.geometry("640x500")
        self.resizable(False, False)
        self.level = "Normal"
        self.job = None
        self.pilih_level()

    def bersihkan(self):
        if self.job:
            self.after_cancel(self.job)
            self.job = None
        for w in self.winfo_children():
            w.destroy()

    def pilih_level(self):
        self.bersihkan()
        tk.Label(self, text="☕ Kafe Tycoon", bg=BG, fg=GOLD, font=("Segoe UI", 22, "bold")).pack(pady=(70, 6))
        tk.Label(self, text="Pilih tingkat kesulitan", bg=BG, fg=TEKS, font=("Segoe UI", 13)).pack(pady=(0, 20))
        info = {"Easy": "Pesanan 1-2 menu · sabar lebih lama",
                "Normal": "Pesanan 1-3 menu · sesuai aturan",
                "Hard": "Pesanan sampai 3 menu · sabar cepat habis & acak"}
        for nama in LEVEL:
            tk.Button(self, text=f"{nama}\n{info[nama]}", width=40, bg=CARD, fg=TEKS, relief="flat",
                font=("Segoe UI", 11, "bold"), command=lambda n=nama: self.mulai(n)).pack(pady=6, ipady=6)

    def mulai(self, level=None):
        self.bersihkan()
        if level:
            self.level = level
        self.kafe = Kafe(LEVEL[self.level])
        self.lbl_atas = tk.Label(self, bg=BG, fg=GOLD, font=("Segoe UI", 14, "bold"))
        self.lbl_atas.pack(pady=(15, 5))
        tk.Label(self, text=f"Level {self.level} · antrean (paling kiri dilayani dulu)",
                bg=BG, fg=REDUP).pack()
        self.baris = tk.Frame(self, bg=BG); self.baris.pack(pady=10)
        self.lbl_pesan = tk.Label(self, text="Pilih menu sesuai pesanan pelanggan paling kiri!",
                bg=BG, fg=TEKS, font=("Segoe UI", 12))
        self.lbl_pesan.pack(pady=10)
        panel = tk.Frame(self, bg=BG); panel.pack(pady=10)
        for i, nama in enumerate(MENU):
            tk.Button(panel, text=f"{nama}\n{rupiah(MENU[nama])}", width=13, bg=CARD, fg=TEKS,
                relief="flat", font=("Segoe UI", 11, "bold"),
                command=lambda n=nama: self.klik(n)).grid(row=0, column=i, padx=6, ipady=8)
        self.segarkan()
        self.job = self.after(1000, self.detak)

    def detak(self):
        pesan = self.kafe.detik()
        if pesan:
            self.lbl_pesan.config(text=pesan[-1])
        self.segarkan()
        if self.kafe.selesai():
            self.job = None
            self.akhir()
        else:
            self.job = self.after(1000, self.detak)

    def klik(self, menu):
        if not self.kafe.selesai():
            self.lbl_pesan.config(text=self.kafe.layani(menu))
            self.segarkan()

    def segarkan(self):
        k = self.kafe
        self.lbl_atas.config(text=f"💰 {rupiah(k.uang)}   ⭐ {'★' * k.reputasi}{'☆' * (5 - k.reputasi)}   ⏱ {k.waktu}s")
        for w in self.baris.winfo_children():
            w.destroy()
        for p in k.antrean:
            f = tk.Frame(self.baris, bg=CARD, padx=8, pady=6); f.pack(side="left", padx=5)
            tk.Label(f, text=p.EMOJI, bg=CARD, font=("Segoe UI Emoji", 26)).pack()
            daftar = "\n".join(("✓ " if m not in p.sisa_pesanan else "") + nama_menu(m) for m in p.pesanan)
            tk.Label(f, text=f"{p.NAMA}\n{daftar}", bg=CARD, fg=TEKS, font=("Segoe UI", 9)).pack()
            rasio = p.sabar / p.maks_sabar
            c = tk.Canvas(f, width=70, height=8, bg=BG, highlightthickness=0); c.pack(pady=3)
            c.create_rectangle(0, 0, 70 * rasio, 8, width=0,
                fill="#3BA55D" if rasio > 0.5 else "#D9A21B" if rasio > 0.25 else "#D95F5F")

    def akhir(self):
        k = self.kafe
        sebab = "Reputasi habis!" if k.reputasi <= 0 else "Hari selesai!"
        self.lbl_pesan.config(text=f"{sebab} Pendapatan {rupiah(k.uang)} · {k.dilayani} pelanggan dilayani")
        bar = tk.Frame(self, bg=BG); bar.pack(pady=10)
        tk.Button(bar, text="🔄 Main Lagi", bg=GOLD, fg=BG, relief="flat", font=("Segoe UI", 12, "bold"),
            command=self.mulai).pack(side="left", padx=6, ipady=4)
        tk.Button(bar, text="Ganti Level", bg=CARD, fg=TEKS, relief="flat", font=("Segoe UI", 12, "bold"),
            command=self.pilih_level).pack(side="left", padx=6, ipady=4)


if __name__ == "__main__":
    Aplikasi().mainloop()
