# Dataset awal berdasarkan file DATA SET DATA NILAI SISWA.docx
data_siswa = [
    {"No Absen": 1, "Nama": "Farel Pamungkas", "Jenis Kelamin": "Laki-Laki", "Bahasa Indonesia": 85, "Bahasa Inggris": 85, "Matematika": 60, "Ekonomi": 85},
    {"No Absen": 2, "Nama": "Sentosa", "Jenis Kelamin": "Laki-Laki", "Bahasa Indonesia": 90, "Bahasa Inggris": 85, "Matematika": 65, "Ekonomi": 90},
    {"No Absen": 3, "Nama": "Abdi Jaya", "Jenis Kelamin": "Laki-Laki", "Bahasa Indonesia": 95, "Bahasa Inggris": 80, "Matematika": 70, "Ekonomi": 95},
    {"No Absen": 4, "Nama": "Chintya", "Jenis Kelamin": "Perempuan", "Bahasa Indonesia": 70, "Bahasa Inggris": 80, "Matematika": 75, "Ekonomi": 80},
    {"No Absen": 5, "Nama": "Alex", "Jenis Kelamin": "Laki-Laki", "Bahasa Indonesia": 75, "Bahasa Inggris": 75, "Matematika": 80, "Ekonomi": 75},
    {"No Absen": 6, "Nama": "Nana", "Jenis Kelamin": "Perempuan", "Bahasa Indonesia": 65, "Bahasa Inggris": 75, "Matematika": 85, "Ekonomi": 70},
    {"No Absen": 7, "Nama": "Adin", "Jenis Kelamin": "Perempuan", "Bahasa Indonesia": 80, "Bahasa Inggris": 95, "Matematika": 90, "Ekonomi": 60},
    {"No Absen": 8, "Nama": "Salwa", "Jenis Kelamin": "Perempuan", "Bahasa Indonesia": 70, "Bahasa Inggris": 55, "Matematika": 95, "Ekonomi": 55},
    {"No Absen": 9, "Nama": "Deras", "Jenis Kelamin": "Perempuan", "Bahasa Indonesia": 65, "Bahasa Inggris": 90, "Matematika": 90, "Ekonomi": 65},
    {"No Absen": 10, "Nama": "Daffa", "Jenis Kelamin": "Laki-Laki", "Bahasa Indonesia": 95, "Bahasa Inggris": 90, "Matematika": 55, "Ekonomi": 85}
]

# ================= HELPER FUNCTIONS =================
def hitung_rata_rata(siswa):
    total = siswa['Bahasa Indonesia'] + siswa['Bahasa Inggris'] + siswa['Matematika'] + siswa['Ekonomi']
    return total / 4

def print_table(data_to_print):
    """Fungsi bantuan untuk mencetak tabel agar rapi dan tidak berulang"""
    if not data_to_print:
        print("Data tidak ditemukan.")
        return
    
    header = f"{'No':<4} | {'Nama':<20} | {'JK':<12} | {'B.Ind':<6} | {'B.Ing':<6} | {'Mtk':<5} | {'Eko':<5} | {'Rata-Rata':<10}"
    print(header)
    print("-" * 105)
    
    for siswa in data_to_print:
        rata_rata = hitung_rata_rata(siswa)
        row = f"{siswa['No Absen']:<4} | {siswa['Nama']:<20} | {siswa['Jenis Kelamin']:<12} | {siswa['Bahasa Indonesia']:<6} | {siswa['Bahasa Inggris']:<6} | {siswa['Matematika']:<5} | {siswa['Ekonomi']:<5} | {rata_rata:<10.2f}"
        print(row)
    print("-" * 105)

# ================= CRUD MENUS =================
# 1. READ MENU
def read_menu():
    print("\n" + "="*105)
    print("READ DATA NILAI SISWA".center(105))
    print("="*105)
    if not data_siswa:
        print("Data kosong.")
        return
    
    print_table(data_siswa)
    
    # Rata-rata keseluruhan kelas
    total_rata_rata_kelas = sum(hitung_rata_rata(s) for s in data_siswa)
    avg_kelas = total_rata_rata_kelas / len(data_siswa)
    print(f"{'RATA-RATA KESELURUHAN KELAS':<75} | {avg_kelas:<10.2f}")
    print("="*105)

# 2. CREATE MENU
def create_menu():
    print("\n" + "="*40)
    print("CREATE DATA NILAI SISWA")
    print("="*40)
    
    if data_siswa:
        new_no = max(s['No Absen'] for s in data_siswa) + 1
    else:
        new_no = 1
    print(f"No Absen (Otomatis): {new_no}")
    
    nama = input("Nama: ")
    jk = input("Jenis Kelamin (Laki-Laki/Perempuan): ")
    
    try:
        bi = int(input("Nilai Bahasa Indonesia: "))
        bing = int(input("Nilai Bahasa Inggris: "))
        mtk = int(input("Nilai Matematika: "))
        eko = int(input("Nilai Ekonomi: "))
    except ValueError:
        print("Error: Input nilai harus berupa angka!")
        return
        
    data_siswa.append({
        "No Absen": new_no, "Nama": nama, "Jenis Kelamin": jk,
        "Bahasa Indonesia": bi, "Bahasa Inggris": bing, "Matematika": mtk, "Ekonomi": eko
    })
    print("\n[SUCCESS] Data berhasil ditambahkan!")

# 3. UPDATE MENU
def update_menu():
    print("\n" + "="*40)
    print("UPDATE DATA NILAI SISWA")
    print("="*40)
    read_menu() 
    
    try:
        no_absen = int(input("\nMasukkan No Absen yang ingin diupdate: "))
    except ValueError:
        print("Error: Input harus berupa angka!")
        return
        
    siswa = next((s for s in data_siswa if s['No Absen'] == no_absen), None)
    if not siswa:
        print("[ERROR] Data tidak ditemukan!")
        return
        
    print(f"\nUpdate data untuk: {siswa['Nama']} (Tekan Enter jika tidak ingin mengubah)")
    nama = input(f"Nama [{siswa['Nama']}]: ") or siswa['Nama']
    jk = input(f"Jenis Kelamin [{siswa['Jenis Kelamin']}]: ") or siswa['Jenis Kelamin']
    
    try:
        bi_str = input(f"Bahasa Indonesia [{siswa['Bahasa Indonesia']}]: ")
        bi = int(bi_str) if bi_str else siswa['Bahasa Indonesia']
        bing_str = input(f"Bahasa Inggris [{siswa['Bahasa Inggris']}]: ")
        bing = int(bing_str) if bing_str else siswa['Bahasa Inggris']
        mtk_str = input(f"Matematika [{siswa['Matematika']}]: ")
        mtk = int(mtk_str) if mtk_str else siswa['Matematika']
        eko_str = input(f"Ekonomi [{siswa['Ekonomi']}]: ")
        eko = int(eko_str) if eko_str else siswa['Ekonomi']
    except ValueError:
        print("Error: Input nilai harus berupa angka!")
        return
        
    siswa.update({"Nama": nama, "Jenis Kelamin": jk, "Bahasa Indonesia": bi, "Bahasa Inggris": bing, "Matematika": mtk, "Ekonomi": eko})
    print("\n[SUCCESS] Data berhasil diupdate!")

# 4. DELETE MENU
def delete_menu():
    print("\n" + "="*40)
    print("DELETE DATA NILAI SISWA")
    print("="*40)
    read_menu()
    
    try:
        no_absen = int(input("\nMasukkan No Absen yang ingin dihapus: "))
    except ValueError:
        print("Error: Input harus berupa angka!")
        return
        
    siswa = next((s for s in data_siswa if s['No Absen'] == no_absen), None)
    if not siswa:
        print("[ERROR] Data tidak ditemukan!")
        return
        
    konfirmasi = input(f"Yakin ingin menghapus data atas nama {siswa['Nama']}? (y/n): ")
    if konfirmasi.lower() == 'y':
        data_siswa.remove(siswa)
        print("\n[SUCCESS] Data berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")

# ================= TAMBAHAN MENU BARU =================
# 5. SEARCH MENU (BARU)
def search_menu():
    print("\n" + "="*60)
    print("SEARCH DATA NILAI SISWA")
    print("="*60)
    keyword = input("Masukkan Nama (atau sebagian nama) / No Absen: ").lower()
    
    hasil = []
    for siswa in data_siswa:
        # Cari berdasarkan nama (case-insensitive) atau No Absen
        if keyword in siswa['Nama'].lower() or keyword == str(siswa['No Absen']):
            hasil.append(siswa)
            
    print(f"\nHasil pencarian untuk kata kunci '{keyword}':")
    print_table(hasil)

# 6. STATISTICS MENU (BARU)
def statistics_menu():
    print("\n" + "="*60)
    print("STATISTIK & LAPORAN KELAS")
    print("="*60)
    if not data_siswa:
        print("Data kosong.")
        return
        
    # Mencari siswa dengan rata-rata tertinggi dan terendah
    tertinggi = max(data_siswa, key=lambda x: hitung_rata_rata(x))
    terendah = min(data_siswa, key=lambda x: hitung_rata_rata(x))
    
    print(f"\n🏆 Siswa dengan Rata-Rata TERTINGGI: {tertinggi['Nama']} ({hitung_rata_rata(tertinggi):.2f})")
    print(f"📉 Siswa dengan Rata-Rata TERENDAH : {terendah['Nama']} ({hitung_rata_rata(terendah):.2f})")
    
    # Menghitung jumlah siswa yang lulus (Misal KKM Rata-rata = 75)
    kkm = 75
    lulus = sum(1 for s in data_siswa if hitung_rata_rata(s) >= kkm)
    tidak_lulus = len(data_siswa) - lulus
    
    print(f"\n--- Analisis Kelulusan (KKM Rata-rata = {kkm}) ---")
    print(f"✅ Jumlah Siswa Lulus      : {lulus} siswa")
    print(f"❌ Jumlah Siswa Tidak Lulus : {tidak_lulus} siswa")

# 7. SORT MENU (BARU)
def sort_menu():
    print("\n" + "="*60)
    print("URUTKAN DATA NILAI SISWA")
    print("="*60)
    print("1. Urutkan berdasarkan Nama (A-Z)")
    print("2. Urutkan berdasarkan Rata-Rata (Tertinggi -> Terendah)")
    print("3. Urutkan berdasarkan Rata-Rata (Terendah -> Tertinggi)")
    pilihan = input("Pilih opsi (1-3): ")
    
    if pilihan == '1':
        data_siswa.sort(key=lambda x: x['Nama'])
        print("\n[SUCCESS] Data diurutkan berdasarkan Nama (A-Z).")
    elif pilihan == '2':
        data_siswa.sort(key=lambda x: hitung_rata_rata(x), reverse=True)
        print("\n[SUCCESS] Data diurutkan berdasarkan Rata-Rata (Peringkat 1 di atas).")
    elif pilihan == '3':
        data_siswa.sort(key=lambda x: hitung_rata_rata(x))
        print("\n[SUCCESS] Data diurutkan berdasarkan Rata-Rata (Terendah di atas).")
    else:
        print("[ERROR] Pilihan tidak valid.")
        return
        
    print("\nData setelah diurutkan:")
    print_table(data_siswa)

# ================= MAIN MENU =================
def main_menu():
    while True:
        print("\n" + "="*35)
        print("MAIN MENU DATA NILAI SISWA")
        print("="*35)
        print(" 1. Read Menu      (Lihat Data)")
        print(" 2. Create Menu    (Tambah Data)")
        print(" 3. Update Menu    (Ubah Data)")
        print(" 4. Delete Menu    (Hapus Data)")
        print("------------------------------------")
        print(" 5. Search Menu    (Cari Data)")
        print(" 6. Statistics     (Statistik Kelas)")
        print(" 7. Sort Menu      (Urutkan Data)")
        print("------------------------------------")
        print(" 8. Exit           (Keluar)")
        print("="*35)
        
        pilihan = input("Pilih menu (1-8): ")
        
        if pilihan == '1': read_menu()
        elif pilihan == '2': create_menu()
        elif pilihan == '3': update_menu()
        elif pilihan == '4': delete_menu()
        elif pilihan == '5': search_menu()
        elif pilihan == '6': statistics_menu()
        elif pilihan == '7': sort_menu()
        elif pilihan == '8':
            print("Terima kasih! Program selesai.")
            break
        else:
            print("[ERROR] Pilihan tidak valid. Silakan coba lagi.")

# Menjalankan program
if __name__ == "__main__":
    main_menu()