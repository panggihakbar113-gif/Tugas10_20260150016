# ==========================================
# PROGRAM SISTEM INVENTARIS TOKO MAJU JAYA
# ==========================================

# Tuple untuk kategori barang
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# List of Dictionaries untuk database barang
database_barang = []

# Set untuk menyimpan ID unik
set_id_terdaftar = set()


# 2. FUNGSI TAMBAH BARANG (CREATE)
def tambah_barang():
    print("\n=== TAMBAH BARANG ===")

    id_barang = input("Masukkan ID Barang: ").upper()

    # Validasi ID menggunakan Set
    if id_barang in set_id_terdaftar:
        print("Error: ID Barang sudah terdaftar!")
        return

    nama = input("Masukkan Nama Barang: ")

    # Error handling harga dan stok
    while True:
        try:
            harga = int(input("Masukkan Harga: Rp"))
            if harga < 0:
                print("Harga tidak boleh negatif!")
                continue
            break
        except ValueError:
            print("Error: Harga harus berupa angka!")

    while True:
        try:
            stok = int(input("Masukkan Stok: "))
            if stok < 0:
                print("Stok tidak boleh negatif!")
                continue
            break
        except ValueError:
            print("Error: Stok harus berupa angka!")

    # Menampilkan kategori
    print("\nKategori Barang:")
    for i, kategori in enumerate(KATEGORI_BARANG, 1):
        print(f"{i}. {kategori}")

    while True:
        try:
            pilihan = int(input("Pilih kategori (1-4): "))
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                kategori = KATEGORI_BARANG[pilihan - 1]
                break
            print("Pilihan kategori tidak tersedia!")
        except ValueError:
            print("Masukkan angka!")

    # Menyimpan barang
    barang = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }

    database_barang.append(barang)
    set_id_terdaftar.add(id_barang)

    print("\nBarang berhasil ditambahkan!")


# 3. FUNGSI LIHAT SEMUA BARANG (READ)
def lihat_barang():
    print("\n=== DAFTAR INVENTARIS BARANG ===")

    if not database_barang:
        print("Belum ada barang dalam inventaris.")
        return

    print("-" * 90)
    print(f"{'ID':<12} {'Nama Barang':<20} {'Harga':<18} {'Stok':<8} {'Kategori':<15} {'Status'}")
    print("-" * 90)

    for barang in database_barang:
        status = "Stok Menipis" if barang["stok"] < 3 else "Aman"

        print(
            f"{barang['id_barang']:<12} "
            f"{barang['nama']:<20} "
            f"Rp{barang['harga']:<16,} "
            f"{barang['stok']:<8} "
            f"{barang['kategori']:<15} "
            f"{status}"
        )

    print("-" * 90)


# 4. FUNGSI HAPUS BARANG (DELETE)
def hapus_barang():
    print("\n=== HAPUS BARANG ===")

    id_barang = input("Masukkan ID Barang yang ingin dihapus: ").upper()

    # Mencari barang berdasarkan ID
    barang = next(
        (b for b in database_barang if b["id_barang"] == id_barang),
        None
    )

    if barang is None:
        print("Barang tidak ditemukan")
    else:
        database_barang.remove(barang)
        set_id_terdaftar.discard(id_barang)
        print(f"Barang dengan ID {id_barang} berhasil dihapus!")


# 5. MENU UTAMA
def menu_utama():
    while True:
        print("\n================================")
        print(" SISTEM INVENTARIS MAJU JAYA")
        print("================================")
        print("1. Tambah Barang")
        print("2. Lihat Semua Barang")
        print("3. Hapus Barang")
        print("4. Keluar")
        print("================================")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan program!")
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid! Silakan coba lagi.")


# Menjalankan program
menu_utama()
