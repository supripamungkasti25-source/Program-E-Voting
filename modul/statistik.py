from modul.utils import load_json

FILE_PEMILIH = "data/pemilih.json"
FILE_CALON = "data/calon.json"


def tampilkan_statistik():
    pemilih_list = load_json(FILE_PEMILIH)
    calon_list = load_json(FILE_CALON)

    total_pemilih = len(pemilih_list)
    sudah_memilih = sum(1 for p in pemilih_list if p['sudah_memilih'])

    # Hitung persentase partisipasi
    persentase = (sudah_memilih / total_pemilih *
                  100) if total_pemilih > 0 else 0.0

    # Cari calon suara terbanyak
    pemenang = []
    max_suara = -1
    for c in calon_list:
        if c['jumlah_suara'] > max_suara:
            max_suara = c['jumlah_suara']
            pemenang = [c['nama']]
        elif c['jumlah_suara'] == max_suara and max_suara != -1:
            pemenang.append(c['nama'])

    print("\n=== ANALISIS STATISTIK PEMILU ===")
    print(f"• Total Pemilih Terdaftar    : {total_pemilih}")
    print(f"• Jumlah yang Sudah Memilih : {sudah_memilih}")
    print(f"• Persentase Partisipasi     : {persentase:.2f}%")

    if max_suara > 0:
        nama_pemenang = ", ".join(pemenang)
        print(
            f"• Calon Suara Terbanyak      : {nama_pemenang} ({max_suara} Suara)")
    else:
        print("• Calon Suara Terbanyak      : Belum ada suara masuk")
