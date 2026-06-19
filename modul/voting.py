from modul.utils import load_json, save_json

FILE_PEMILIH = "data/pemilih.json"
FILE_CALON = "data/calon.json"


def proses_voting(id_pemilih, id_calon):
    pemilih_list = load_json(FILE_PEMILIH)
    calon_list = load_json(FILE_CALON)

    if not pemilih_list:
        print("ℹ️ Tidak ada data pemilih terdaftar.")
        return False
    if not calon_list:
        print("ℹ️ Tidak ada data calon.")
        return False

    # Cari pemilih
    pemilih = None
    for p in pemilih_list:
        if p.get("id") == id_pemilih:
            pemilih = p
            break

    if pemilih is None:
        print(f"❌ Pemilih dengan ID '{id_pemilih}' tidak ditemukan.")
        return False

    if pemilih.get("sudah_memilih") is True:
        print(f"❌ Pemilih '{id_pemilih}' sudah pernah memilih.")
        return False

    # Cari calon
    calon = None
    for c in calon_list:
        if c.get("id") == id_calon:
            calon = c
            break

    if calon is None:
        print(f"❌ Calon dengan ID '{id_calon}' tidak ditemukan.")
        return False

    # Proses voting
    calon["jumlah_suara"] = int(calon.get("jumlah_suara", 0)) + 1
    pemilih["sudah_memilih"] = True
    pemilih["pilihan_calon"] = id_calon

    save_json(FILE_CALON, calon_list)
    save_json(FILE_PEMILIH, pemilih_list)

    print("✅ Voting berhasil dicatat.")
    return True
