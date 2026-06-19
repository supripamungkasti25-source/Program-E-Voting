from modul.utils import load_json, save_json

FILE_CALON = "data/calon.json"


def tambah_calon(id_calon, nama, visi):
    calon_list = load_json(FILE_CALON)

    # Validasi ID unik
    for c in calon_list:
        if c['id'] == id_calon:
            print(f"❌ Error: ID Calon {id_calon} sudah digunakan!")
            return False

    baru = {
        "id": id_calon,
        "nama": nama,
        "visi": visi,
        "jumlah_suara": 0
    }
    calon_list.append(baru)
    save_json(FILE_CALON, calon_list)
    print(f"✅ Calon Ketua '{nama}' berhasil ditambahkan.")
    return True


def tampilkan_hasil_sementara():
    calon_list = load_json(FILE_CALON)
    if not calon_list:
        print("ℹ️ Belum ada data calon ketua.")
        return
    print("\n=== HASIL PEROLEHAN SUARA SEMENTARA ===")
    print(f"{'ID':<8} | {'Nama Calon':<20} | {'Visi Misi':<30} | {'Jumlah Suara':<12}")
    print("-" * 78)
    for c in calon_list:
        print(
            f"{c['id']:<8} | {c['nama']:<20} | {c['visi']:<30} | {c['jumlah_suara']:<12}")
