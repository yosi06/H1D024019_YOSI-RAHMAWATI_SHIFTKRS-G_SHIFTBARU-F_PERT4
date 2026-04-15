import tkinter as tk
from tkinter import messagebox

knowledge_base = {
    "RAM Rusak": {
        "gejala": ["blue_screen", "sering_restart", "gagal_booting"],
        "solusi": "Coba lepas lalu pasang lagi RAM-nya dengan benar. Kalau kotor, bersihkan bagian pin-nya pakai penghapus karet. Bisa juga dicoba nyalain dengan satu keping RAM saja untuk memastikan."
    },
    "Overheat Prosesor": {
        "gejala": ["mati_sendiri", "kipas_berisik", "panas_berlebihan"],
        "solusi": "Bersihkan debu yang ada di kipas dan heatsink. Kalau perlu, ganti thermal paste prosesor. Pastikan juga ventilasi laptop atau casing tidak tertutup supaya sirkulasi udara lancar."
    },
    "VGA Bermasalah": {
        "gejala": ["layar_artefak", "layar_blank", "blue_screen"],
        "solusi": "Coba update atau install ulang driver VGA. Kalau pakai VGA eksternal, lepas lalu pasang kembali dengan benar. Periksa juga apakah suhu VGA terlalu panas."
    },
    "Hardisk Corrupt": {
        "gejala": ["booting_lambat", "gagal_booting", "file_hilang"],
        "solusi": "Jalankan perintah chkdsk lewat Command Prompt untuk cek kondisi hardisk. Sebaiknya segera backup data penting. Kalau kondisinya sudah parah, pertimbangkan ganti ke SSD."
    },
    "Power Supply Lemah": {
        "gejala": ["mati_sendiri", "tidak_bisa_hidup", "sering_restart"],
        "solusi": "Periksa adaptor atau charger, pastikan masih normal. Kalau untuk PC, bisa cek tegangan PSU pakai multimeter. Kalau ragu, coba gunakan PSU lain untuk memastikan."
    }
}

semua_gejala = [
    ("blue_screen",      "Komputernya sering blue screen (layar biru)?"),
    ("sering_restart",   "Sering restart sendiri tiba-tiba waktu dipakai?"),
    ("gagal_booting",    "Susah nyala atau stuck waktu booting?"),
    ("mati_sendiri",     "Pernah mati sendiri padahal lagi dipake?"),
    ("kipas_berisik",    "Suara kipannya berisik atau berputar kencang terus?"),
    ("panas_berlebihan", "Badan laptop atau casingnya panas banget waktu dipakai?"),
    ("layar_artefak",    "Ada garis-garis atau kotak aneh yang muncul di layar?"),
    ("layar_blank",      "Layarnya sering gelap sendiri padahal laptop masih nyala?"),
    ("booting_lambat",   "Proses nyalanya lama banget, lebih dari biasanya?"),
    ("file_hilang",      "Ada file yang tiba-tiba hilang atau tidak bisa dibuka?"),
    ("tidak_bisa_hidup", "Komputernya tidak bisa nyala sama sekali?"),
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosis Kerusakan Komputer")
        self.root.geometry("480x320")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        tk.Label(
            root,
            text="Sistem Pakar Kerusakan Komputer",
            font=("Courier New", 13, "bold"),
            bg="#1e1e2e", fg="#cdd6f4"
        ).pack(pady=(20, 5))

        tk.Label(
            root,
            text="Jawab pertanyaan berikut untuk mendeteksi kerusakan",
            font=("Courier New", 9),
            bg="#1e1e2e", fg="#6c7086"
        ).pack()

        self.frame_pertanyaan = tk.Frame(root, bg="#313244", padx=15, pady=15)
        self.frame_pertanyaan.pack(fill="x", padx=25, pady=15)

        self.label_pertanyaan = tk.Label(
            self.frame_pertanyaan,
            text="Klik 'Mulai Diagnosa' untuk memulai.",
            font=("Courier New", 10),
            bg="#313244", fg="#cdd6f4",
            wraplength=380,
            justify="left"
        )
        self.label_pertanyaan.pack()

        self.frame_tombol_jawaban = tk.Frame(root, bg="#1e1e2e")
        self.frame_tombol_jawaban.pack(pady=5)

        self.btn_ya = tk.Button(
            self.frame_tombol_jawaban,
            text="Ya",
            width=12,
            font=("Courier New", 10),
            bg="#a6e3a1", fg="#1e1e2e",
            state=tk.DISABLED,
            command=lambda: self.jawab(True)
        )
        self.btn_ya.pack(side=tk.LEFT, padx=10)

        self.btn_tidak = tk.Button(
            self.frame_tombol_jawaban,
            text="Tidak",
            width=12,
            font=("Courier New", 10),
            bg="#f38ba8", fg="#1e1e2e",
            state=tk.DISABLED,
            command=lambda: self.jawab(False)
        )
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

        self.btn_mulai = tk.Button(
            root,
            text="Mulai Diagnosa",
            width=20,
            font=("Courier New", 10, "bold"),
            bg="#89b4fa", fg="#1e1e2e",
            command=self.mulai_diagnosa
        )
        self.btn_mulai.pack(pady=10)

    def mulai_diagnosa(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        self.btn_mulai.configure(state=tk.DISABLED)
        self.btn_ya.configure(state=tk.NORMAL)
        self.btn_tidak.configure(state=tk.NORMAL)

        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            _, teks = semua_gejala[self.index_pertanyaan]
            nomor = self.index_pertanyaan + 1
            total = len(semua_gejala)
            self.label_pertanyaan.config(
                text=f"[{nomor}/{total}]  {teks}"
            )
        else:
            self.proses_hasil()

    def jawab(self, jawaban_ya):
        if jawaban_ya:
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil_kerusakan = []

        for nama_kerusakan, data in knowledge_base.items():
            gejala_syarat = data["gejala"]
            if all(g in self.gejala_terpilih for g in gejala_syarat):
                hasil_kerusakan.append(nama_kerusakan)

        if hasil_kerusakan:
            pesan = "Kerusakan Terdeteksi!!!:\n\n"
            for nama in hasil_kerusakan:
                solusi = knowledge_base[nama]["solusi"]
                pesan += f"▸ {nama}\n"
                pesan += f"  Solusi: {solusi}\n\n"
        else:
            pesan = (
                "Tidak terdeteksi kerusakan spesifik.\n\n"
                "Kemungkinan masalah ringan atau gejala tidak cukup.\n"
                "Coba periksa ke teknisi jika masalah berlanjut."
            )

        messagebox.showinfo("Hasil Diagnosa", pesan)

        self.label_pertanyaan.config(text="Diagnosa selesai. Ingin mengulang?")
        self.btn_ya.configure(state=tk.DISABLED)
        self.btn_tidak.configure(state=tk.DISABLED)
        self.btn_mulai.configure(state=tk.NORMAL, text="Ulangi Diagnosa")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakar(root)
    root.mainloop()