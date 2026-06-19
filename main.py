from modul.utils import clear_screen
from modul.pemilih import tambah_pemilih, tampilkan_pemilih
from modul.calon import tambah_calon, tampilkan_hasil_sementara
from modul.voting import proses_voting
from modul.statistik import tampilkan_statistik


def menu_utama():
    while True:
        print("\n=========================================")
        print("    SISTEM SIMULASI E-VOTING MAHASISWA   ")
        print("=========================================")
        print("1. Daftarkan Pemilih Baru")
        print("2. Daftarkan Calon Ketua")
        print("3. Mulai Proses Voting (Coblos)")
        print("4. Tampilkan Hasil Suara Sementara")
        print("5. Lihat Statistik & Analisis Pemilu")
        print("6. Lihat Daftar Seluruh Pemilih")
        print("7. Keluar Aplikasi")
        print("=========================================")

        pilihan = input("Pilih Menu (1-7): ").strip()

        if pilihan == "1":
            clear_screen()
            print("=== REGISTRASI PEMILIH BARU ===")
            id_p = input("Masukkan ID Pemilih (contoh: PM001): ").strip()
            nama = input("Masukkan Nama Lengkap: ").strip()
            jurusan = input("Masukkan Jurusan/Prodi: ").strip()
            if id_p and nama and jurusan:
                tambah_pemilih(id_p, nama, jurusan)
            else:
                print("❌ Semua kolom input harus diisi!")

        elif pilihan == "2":
            clear_screen()
            print("=== REGISTRASI CALON KETUA ===")
            id_c = input("Masukkan ID Calon (contoh: CL001): ").strip()
            nama = input("Masukkan Nama Calon: ").strip()
            visi = input("Masukkan Visi & Misi Singkat: ").strip()
            if id_c and nama and visi:
                tambah_calon(id_c, nama, visi)
            else:
                print("❌ Semua kolom input harus diisi!")

        elif pilihan == "3":
            clear_screen()
            print("=== BILIK SUARA ELEKTRONIK ===")
            id_p = input("Masukkan ID Pemilih Anda: ").strip()
            id_c = input("Masukkan ID Calon Ketua Pilihan Anda: ").strip()
            if id_p and id_c:
                proses_voting(id_p, id_c)
            else:
                print("❌ ID Pemilih dan ID Calon tidak boleh kosong!")

        elif pilihan == "4":
            clear_screen()
            tampilkan_hasil_sementara()

        elif pilihan == "5":
            clear_screen()
            tampilkan_statistik()

        elif pilihan == "6":
            clear_screen()
            tampilkan_pemilih()

        elif pilihan == "7":
            print(
                "\nAplikasi ditutup. Terima kasih telah mensimulasikan pemilu demokratis!")
            break
        else:
            print("❌ Pilihan menu tidak valid! Silakan masukkan angka 1-7.")


if __name__ == "__main__":
    clear_screen()
    menu_utama()
