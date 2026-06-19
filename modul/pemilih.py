from modul.utils import load_json, save_json

FILE_PEMILIH = "data/pemilih.json"


def tambah_pemilih(id_pemilih, nama, jurusan):
    pemilih_list = load_json(FILE_PEMILIH)

    # Validasi ID unik
    for p in pemilih_list:
        if p.get('id') == id_pemilih:
            print(f"❌ Error: ID Pemilih {id_pemilih} sudah digunakan!")
            return False

    baru = {
        "id": id_pemilih,
        "nama": nama,
        "jurusan": jurusan,
        "sudah_memilih": False,
        "pilihan_calon": None
    }

    pemilih_list.append(baru)
    save_json(FILE_PEMILIH, pemilih_list)
    print(f"✅ Pemilih '{nama}' berhasil ditambahkan.")
    return True


def tampilkan_pemilih():
    pemilih_list = load_json(FILE_PEMILIH)
    if not pemilih_list:
        print("ℹ️ Belum ada data pemilih.")
        return

    print("\n=== DAFTAR SELURUH PEMILIH ===")
    print(f"{'ID':<10} | {'Nama':<25} | {'Jurusan':<20} | {'Sudah Memilih':<15} | {'Pilihan'}")
    print("-" * 95)

    for p in pemilih_list:
        sudah = "Ya" if p.get('sudah_memilih') else "Tidak"
        pilihan = p.get('pilihan_calon') if p.get(
            'pilihan_calon') is not None else "-"
        print(
            f"{p.get('id', ''):<10} | {p.get('nama', ''):<25} | {p.get('jurusan', ''):<20} | {sudah:<15} | {pilihan}"
        )
