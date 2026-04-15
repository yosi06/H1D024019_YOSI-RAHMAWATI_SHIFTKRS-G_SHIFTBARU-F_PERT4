gejala_pasien = []

def tanya_gejala(kode_gejala, teks_pertanyaan):
    jawaban = input(f"{teks_pertanyaan} (y/t): ").lower()
    
    if jawaban == 'y':
        gejala_pasien.append(kode_gejala)

def jalankan_diagnosa():
    print("\n--- Hasil Analisis Sistem ---")
    
    terdeteksi = False

    if "nyeri_otot" in gejala_pasien and "muntah" in gejala_pasien and "kejang" in gejala_pasien:
        print(">> Anda terdeteksi: Malaria Tertiana")
        terdeteksi = True

    if "nyeri_otot" in gejala_pasien and "menggigil" in gejala_pasien and "tidak_enak_badan" in gejala_pasien:
        print(">> Anda terdeteksi: Malaria Quartana")
        terdeteksi = True

    if "keringat_dingin" in gejala_pasien and "sakit_kepala" in gejala_pasien and "mimisan" in gejala_pasien and "mual" in gejala_pasien:
        print(">> Anda terdeteksi: Malaria Tropika")
        terdeteksi = True

    if not terdeteksi:
        print(">> Tidak terdeteksi penyakit malaria berdasarkan gejala yang Anda masukkan.")

if __name__ == "__main__":
    print("=== Sistem Diagnosa Malaria (Console) ===")
    
    pertanyaan = [
        ("nyeri_otot", "Apakah Anda merasa nyeri otot?"),
        ("muntah", "Apakah Anda muntah-muntah?"),
        ("kejang", "Apakah Anda mengalami kejang-kejang?"),
        ("menggigil", "Apakah Anda sering menggigil?"),
        ("tidak_enak_badan", "Apakah Anda merasa tidak enak badan?"),
        ("keringat_dingin", "Apakah Anda keluar keringat dingin?"),
        ("sakit_kepala", "Apakah Anda merasa sakit kepala?"),
        ("mimisan", "Apakah Anda mengalami mimisan?"),
        ("mual", "Apakah Anda merasa mual?"),
        ("demam", "Apakah Anda mengalami demam?")
    ]
    
    for kode, teks in pertanyaan:
        tanya_gejala(kode, teks)
    
    jalankan_diagnosa()