import time

# Inisiasi Variabel Awal
bebanTugas = -1
tanggal = None
bulan = None
id = 0
batasJam = None
pengali = None

StatusTugas = {}
fitur = ["1. Masukan Tugas", "2. Cek Beban Tugas", "3. Rekomendasi Penyelesaian Tugas", "4. Rekomendasi Non Akademik", 
        "5. Cetak Tugas", "6. Peringatan", "7. Melaporkan Progress Tugas", "8. Exit" ]
daftarTugas = []
# Ini matriks ukuran JumlahTugas x 5
# Kolom 1 Nama Tugasnya
# Kolom 2 Deadline nya berapa lama lagi
# Kolom 3 Skala Prioritas nya (1, 2, 3), 1 paling rendah, 3 paling tinggi
# Kolom 4 Estimasi waktu pengerjaan
# Kolom 5 ID Tugas

# Pengali bantalan waktu sesuai profil pengerjaan user
RAJIN = 1.1
MODERATE = 1.5
MALAS = 2

def bacaInt(pesan):
    # Program bacaInt
    # Meminta input bilangan bulat dari pengguna dan mengulang sampai input valid.

    # Kamus
    # pesan : str (parameter, teks yang ditampilkan saat meminta input)
    # (nilai kembalian) : int

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Meminta input bilangan bulat, mengulang kalau user salah ketik
    while True:  # Ulangi sampai input valid
        try:  # Coba ubah input menjadi bilangan bulat
            return int(input(pesan))  # Jika berhasil, kembalikan nilainya
        except ValueError:  # Jika gagal (bukan angka bulat)
            print("Input harus berupa angka bulat, coba lagi.")  # Tampilkan pesan kesalahan lalu ulangi

def bacaFloat(pesan):
    # Program bacaFloat
    # Meminta input angka (boleh desimal) dari pengguna dan mengulang sampai input valid.

    # Kamus
    # pesan : str (parameter, teks yang ditampilkan saat meminta input)
    # (nilai kembalian) : float

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Meminta input angka (boleh desimal), mengulang kalau user salah ketik
    while True:  # Ulangi sampai input valid
        try:  # Coba ubah input menjadi angka (float)
            return float(input(pesan))  # Jika berhasil, kembalikan nilainya
        except ValueError:  # Jika gagal (bukan angka)
            print("Input harus berupa angka, coba lagi.")  # Tampilkan pesan kesalahan lalu ulangi

def nentuinBulan(bulan):
    # Program nentuinBulan
    # Mengubah nomor bulan (1-12) menjadi nama bulan.

    # Kamus
    # bulan : int (parameter, nomor bulan)
    # namaBulan : list of str (daftar nama bulan Januari-Desember)
    # (nilai kembalian) : str

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    namaBulan = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",  # Siapkan daftar nama bulan
                 "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    if 1 <= bulan <= 12:  # Jika nomor bulan valid (1-12)
        return namaBulan[bulan - 1]  # Kembalikan nama bulan yang sesuai
    return str(bulan)  # Jika tidak valid, kembalikan nomor bulan sebagai teks

def buffer():
    # Program buffer
    # Mencetak garis pembatas agar tampilan terminal lebih mudah dibaca.

    # Kamus
    # (tidak ada variabel)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Program untuk memberikan sebuah pembatas, sehingga tampilan terminal
    # menjadi lebih mudah dilihat
    print("===============================================")  # Cetak garis pembatas
    return  # Selesai

def ratakan(teks, lebar):
    # Program ratakan
    # Menambahkan spasi di belakang teks sampai panjangnya sesuai lebar kolom.

    # Kamus
    # teks : str (parameter, teks yang akan diratakan)
    # lebar : int (parameter, lebar kolom yang diinginkan)
    # kurang : int (jumlah spasi yang perlu ditambahkan)
    # (nilai kembalian) : str

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Menambah spasi di belakang teks sampai panjangnya sesuai lebar kolom
    teks = str(teks)  # Pastikan teks bertipe str
    kurang = lebar - len(teks)  # Hitung kekurangan panjang teks terhadap lebar kolom
    return teks + " " * kurang  # Kembalikan teks ditambah spasi

def profil():
    # Program profil
    # Menentukan profil pengerjaan tugas pengguna, hasilnya berupa pengali yang dipakai
    # sebagai bantalan estimasi waktu pengerjaan.

    # Kamus
    # RAJIN, MODERATE, MALAS : float/int (konstanta global, pengali waktu)
    # pilihan : int (pilihan profil dari pengguna)
    # (nilai kembalian) : float/int (pengali sesuai profil)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Subprogram untuk mengetahui profil user dalam mengerjakan tugas
    # Hasilnya berupa pengali yang dipakai sebagai bantalan estimasi waktu pengerjaan
    print()
    print("Profil pengerjaanmu: ")  # Tampilkan pilihan profil pengerjaan
    print("1. Rajin")
    print("2. Moderate")
    print("3. Malas")
    print() 
    while True:  # Ulangi sampai pilihan valid
        pilihan = bacaInt("Pilih (1/2/3): ")  # Baca pilihan profil dari pengguna
        if pilihan == 1:  # Jika memilih Rajin
            return RAJIN  # Kembalikan pengali Rajin
        elif pilihan == 2:  # Jika memilih Moderate
            return MODERATE  # Kembalikan pengali Moderate
        elif pilihan == 3:  # Jika memilih Malas
            return MALAS  # Kembalikan pengali Malas
        else:  # Jika pilihan di luar 1-3
            print("Pilihan tidak valid, coba lagi.")  # Tampilkan pesan kesalahan lalu ulangi

def masukanTugas():
    # Program masukanTugas
    # Menerima tanggal hari ini serta data tugas dari pengguna, lalu menyimpannya ke daftar tugas.

    # Kamus
    # daftarTugas : list of list (global, tiap tugas [nama, deadline, prioritas, estimasi, id])
    # tanggal, bulan : int (global, tanggal dan bulan hari ini)
    # id : int (global, nomor ID tugas berikutnya)
    # pengali : float (global, pengali waktu sesuai profil)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # tanggalLama, bulanLama : int atau None (tanggal dan bulan sebelumnya)
    # selisih : int (selisih hari antara tanggal lama dan baru)
    # tugas : list (satu tugas pada daftarTugas)
    # jumlahTugas : int (jumlah tugas yang akan dimasukkan)
    # i : int (penghitung perulangan)
    # namaTugas : str
    # deadlineTanggal, deadlineBulan : int
    # deadline : int (sisa hari menuju deadline)
    # skalaPrioritas : int (1-3)
    # estimasiWaktu : float (jam)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    #Program untuk memasukan tugas
    global daftarTugas
    global tanggal
    global bulan
    global id
    global pengali
    print("Baik, sekarang kita tentuin tanggal dulu ya!")  # Tampilkan pengantar penentuan tanggal hari ini
    tanggalLama, bulanLama = tanggal, bulan  # Simpan tanggal dan bulan sebelumnya
    while True:  # Ulangi sampai tanggal valid
        tanggal = bacaInt("Tanggal (1-30): ")  # Baca tanggal hari ini
        if 1 <= tanggal <= 30:  # Validasi: tanggal harus 1-30
            break  # Tanggal valid, keluar dari perulangan
        else:
            print("Input kamu keliru, Tolong perhatikan Instruksi!")  # Tampilkan pesan kesalahan lalu ulangi
    while True:  # Ulangi sampai bulan valid
        bulan = bacaInt("Bulan (1-12): ")  # Baca bulan hari ini
        if 1 <= bulan <= 12:  # Validasi: bulan harus 1-12
            break  # Bulan valid, keluar dari perulangan
        else:
            print("Input kamu keliru, Tolong perhatikan Instruksi!")  # Tampilkan pesan kesalahan lalu ulangi
    if tanggalLama is not None:  # Jika sebelumnya sudah pernah memasukkan tanggal
        selisih = (tanggal - tanggalLama) + (bulan - bulanLama) * 30  # Hitung selisih hari (1 bulan = 30 hari)
        for tugas in daftarTugas:  # Perbarui sisa hari setiap tugas lama
            tugas[1] -= selisih  # Kurangi sisa hari dengan selisih
    print()
    buffer()  # Cetak garis pembatas
    while True:  # Ulangi sampai jumlah tugas valid
        jumlahTugas = bacaInt("Sekarang kamu punya berapa tugas yang belum selesai?: ")  # Baca jumlah tugas yang belum selesai
        if jumlahTugas > 0:  # Validasi: jumlah tugas harus lebih dari 0
            break  # Jumlah valid, keluar dari perulangan
        else:
            print("Jumlah tugas harus > 0")  # Tampilkan pesan kesalahan lalu ulangi
    
    # Memasukan tugas-tugas yang dimiliki oleh user
    for i in range(jumlahTugas):  # Ulangi untuk setiap tugas yang dimasukkan
        print(f"\nTugas ke-{i + 1}")
        namaTugas = input("Nama tugas: ")  # Baca nama tugas
        print()
        print("Deadline")
        while True:  # Ulangi sampai tanggal deadline valid
            deadlineTanggal = bacaInt("Tanggal (1-30): ")  # Baca tanggal deadline
            if 1 <= deadlineTanggal <= 30:  # Validasi: tanggal harus 1-30
                break  # Valid, keluar dari perulangan
            else:
                print("Input kamu keliru, Tolong perhatikan Instruksi!")  # Tampilkan pesan kesalahan lalu ulangi
        while True:  # Ulangi sampai bulan deadline valid
            deadlineBulan = bacaInt("Bulan ke (1-12): ")  # Baca bulan deadline
            if 1 <= deadlineBulan <= 12:  # Validasi: bulan harus 1-12
                break  # Valid, keluar dari perulangan
            else:
                print("Input kamu keliru, Tolong perhatikan Instruksi!")  # Tampilkan pesan kesalahan lalu ulangi
                
        # Asumsi 1 bulan 30 hari agar lebih mudah
        deadline = (deadlineTanggal - tanggal) + (deadlineBulan - bulan) * 30  # dalam hari
        print()
        while True:  # Ulangi sampai skala prioritas valid
            skalaPrioritas = bacaInt("Skala Prioritas (1(rendah)-3(tinggi)): ")  # Baca skala prioritas
            if 1 <= skalaPrioritas <=3:  # Validasi: skala harus 1-3
                break  # Valid, keluar dari perulangan
            else:
                print("Input kamu keliru, Tolong perhatikan Instruksi!")  # Tampilkan pesan kesalahan lalu ulangi
        while True:  # Ulangi sampai estimasi waktu valid
            estimasiWaktu = bacaFloat("Estimasi waktu pengerjaan (Jam): ")  # Baca estimasi waktu pengerjaan (jam)
            if estimasiWaktu >= 0:  # Validasi: estimasi tidak boleh negatif
                break  # Valid, keluar dari perulangan
            else:
                print("Estimasi Waktu harus >=0")  # Tampilkan pesan kesalahan lalu ulangi
        
        estimasiWaktu = round(estimasiWaktu * pengali, 1)  # tambah bantalan waktu

        # Format: [nama, deadline, prioritas, estimasi, status (0 = belum)]
        daftarTugas.append([namaTugas, int(deadline), skalaPrioritas, estimasiWaktu, id])  # Simpan tugas ke daftar tugas
        StatusTugas[id] = 0  # Set status tugas menjadi belum selesai
        id += 1  # Naikkan ID untuk tugas berikutnya
    daftarTugas = mengurutkanTugas(daftarTugas)  # Urutkan daftar tugas
    return  # Selesai

def caribebanTugas(daftarTugas):
    # Program caribebanTugas
    # Menghitung total sisa jam pekerjaan dan kebutuhan waktu per hari, lalu menentukan kategori beban tugas.

    # Kamus
    # daftarTugas : list of list (parameter, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # totalJam : float (total sisa pekerjaan dalam jam)
    # kebutuhanHarian : float (jam per hari yang harus disisihkan)
    # tugas : list (satu tugas pada daftarTugas)
    # nama : str
    # deadline : int
    # prioritas : int
    # estimasi : float
    # idTugas : int
    # (nilai kembalian) : float (totalJam)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Menghitung dalam satuan Jam
    # Program untuk menghitung beban tugas yang kamu punya
    if len(daftarTugas) == 0:  # Jika daftar tugas masih kosong
        print("Daftar Tugas kamu masih kosong, Masukkan Tugas Terlebih Dahulu!")  # Beri tahu pengguna bahwa daftar masih kosong
        time.sleep(1)  # Beri jeda 1 detik
        masukanTugas()  # Minta pengguna memasukkan tugas terlebih dahulu
        time.sleep(2)  # Beri jeda 2 detik
    print()
    print("Berikut adalah beban tugas kamu!")  # Tampilkan judul beban tugas
    print()
    totalJam = 0  # Inisialisasi total jam pekerjaan
    kebutuhanHarian = 0  # jam per hari yang harus disisihkan supaya semua tugas sempat selesai
    for tugas in daftarTugas:  # Telusuri setiap tugas
        nama, deadline, prioritas, estimasi, idTugas = tugas  # Ambil data tugas

        if StatusTugas[idTugas] == 1:  # tugas yang sudah selesai tidak dihitung
            continue  # Lewati tugas yang sudah selesai

        totalJam += estimasi  # Tambahkan estimasi ke total jam
        # deadline hari ini / sudah lewat dianggap harus dikerjakan dalam 1 hari
        kebutuhanHarian += estimasi / max(deadline, 1)  # Tambahkan kebutuhan jam per hari tugas ini
    print()
    print(f"Total sisa pekerjaan: {totalJam:.1f} jam")  # Tampilkan total sisa pekerjaan
    print(f"Kebutuhan waktu rata-rata: {kebutuhanHarian:.1f} jam/hari")  # Tampilkan kebutuhan waktu rata-rata
    if kebutuhanHarian < 2:  # Jika kurang dari 2 jam/hari
        print("Kategori Beban Tugas Kamu: Ringan")  # Tampilkan kategori Ringan
    elif kebutuhanHarian < 4:  # Jika 2 sampai kurang dari 4 jam/hari
        print("Kategori Beban Tugas Kamu: Sedang")  # Tampilkan kategori Sedang
    else:  # Jika 4 jam/hari atau lebih
        print("Kategori Beban Tugas Kamu: Berat")  # Tampilkan kategori Berat
    return totalJam  # Kembalikan total jam

def cetakTugas(daftarTugas):
    # Program cetakTugas
    # Mencetak daftar tugas yang sudah diurutkan dalam bentuk tabel.

    # Kamus
    # daftarTugas : list of list (parameter, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # lebarNama : int (lebar kolom nama tugas)
    # lebarTabel : int (lebar seluruh tabel)
    # garis : str (garis pemisah tabel)
    # judul : str (judul tabel)
    # jarak : int (jumlah spasi agar judul berada di tengah)
    # tugas : list (satu tugas pada daftarTugas)
    # nomor : int (ID tugas)
    # nama : str
    # sisaHari : int
    # skala : int
    # estimasi : float
    # status : int (0/1)
    # sisaWaktu, prioritas, tulisanStatus : str (teks untuk ditampilkan)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    #Program untuk mencetak tugas yang sudah diurutkan dalam bentuk tabel
    # Isi satu tugas: [nama, sisa hari, prioritas, estimasi (jam), status (0/1)]

    # Kalau belum ada tugas, tidak perlu mencetak tabel
    if len(daftarTugas) == 0:  # Jika belum ada tugas
        print("\nBelum ada tugas yang tercatat.")  # Beri tahu pengguna bahwa belum ada tugas
        print("Masukkan Tugas terlebih dahulu")  # Minta pengguna memasukkan tugas
        masukanTugas()  # Panggil fitur memasukkan tugas
        time.sleep(2)  # Beri jeda 2 detik

    # Mencari nama tugas terpanjang supaya kolom nama cukup lebar (minimal 10)
    lebarNama = 10  # Lebar minimal kolom nama
    for tugas in daftarTugas:  # Telusuri semua tugas
        if len(tugas[0]) > lebarNama:  # Jika nama lebih panjang dari lebar saat ini
            lebarNama = len(tugas[0])  # Perbarui lebar kolom
    lebarNama = lebarNama + 2  # Tambah 2 untuk jarak antar kolom

    # Garis pemisah dan judul tabel
    lebarTabel = lebarNama + 56  # Hitung lebar seluruh tabel
    garis = "-" * lebarTabel  # Buat garis pemisah
    judul = "DAFTAR TUGAS (URUT PRIORITAS)"  # Tentukan judul tabel
    jarak = (lebarTabel - len(judul)) // 2  # Hitung spasi agar judul berada di tengah

    print()  # Cetak baris kosong
    print(garis)  # Cetak garis atas
    print(" " * jarak + judul)  # Cetak judul tabel
    print(garis)  # Cetak garis bawah judul
    print(ratakan("ID", 4) + ratakan("Nama Tugas", lebarNama) + ratakan("Sisa Waktu", 15)  # Cetak header kolom
          + ratakan("Prioritas", 13) + ratakan("Estimasi", 12) + ratakan("Status", 8))
    print(garis)  # Cetak garis bawah header

    # Isi tabel: satu baris untuk satu tugas
    for tugas in daftarTugas:  # Telusuri setiap tugas untuk dicetak per baris
        nomor = tugas[4]  # Ambil ID tugas
        nama = tugas[0]  # Ambil nama tugas
        sisaHari = tugas[1]  # Ambil sisa hari
        skala = tugas[2]  # Ambil skala prioritas
        estimasi = tugas[3]  # Ambil estimasi waktu
        status = StatusTugas[nomor]  # Ambil status tugas

        # Mengubah sisa hari menjadi tulisan yang mudah dibaca
        if sisaHari < 0:  # Jika deadline sudah lewat
            sisaWaktu = "Lewat " + str(abs(sisaHari)) + " hari"  # Teks: lewat beberapa hari
        elif sisaHari == 0:  # Jika deadline hari ini
            sisaWaktu = "Hari ini"  # Teks: hari ini
        else:  # Jika deadline masih beberapa hari lagi
            sisaWaktu = str(sisaHari) + " hari"  # Teks: sisa hari

        # Mengubah skala prioritas menjadi label
        if skala == 3:  # Jika skala 3
            prioritas = "3 (Tinggi)"  # Label prioritas Tinggi
        elif skala == 2:  # Jika skala 2
            prioritas = "2 (Sedang)"  # Label prioritas Sedang
        else:  # Selain itu (skala 1)
            prioritas = "1 (Rendah)"  # Label prioritas Rendah

        # Mengubah status 0/1 menjadi tulisan
        if status == 1:  # Jika tugas sudah selesai
            tulisanStatus = "Selesai"  # Teks status Selesai
        else:  # Jika tugas belum selesai
            tulisanStatus = "Belum"  # Teks status Belum

        # Mencetak satu baris tabel
        print(ratakan(nomor, 4) + ratakan(nama, lebarNama) + ratakan(sisaWaktu, 15)  # Cetak satu baris tabel untuk tugas ini
              + ratakan(prioritas, 13) + ratakan(str(estimasi) + " jam", 12)
              + ratakan(tulisanStatus, 8))
    print(garis)  # Cetak garis penutup tabel
    return  # Selesai

def mengurutkanTugas(daftarTugas):
    # Program mengurutkanTugas
    # Mengurutkan daftar tugas berdasarkan status, deadline, lalu prioritas.

    # Kamus
    # daftarTugas : list of list (parameter, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # (nilai kembalian) : list of list (daftar tugas yang sudah terurut)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Urutkan berdasarkan status, deadline, lalu prioritas
    daftarTugas.sort(key=lambda tugas: (StatusTugas[tugas[4]], tugas[1], -tugas[2]))  # Urutkan menurut status, deadline terdekat, lalu prioritas tertinggi
    return daftarTugas  # Kembalikan daftar yang sudah terurut
    
def peringatan(daftarTugas):
    # Program peringatan
    # Menampilkan peringatan untuk tugas belum selesai yang deadline-nya sudah dekat atau terlewat.

    # Kamus
    # daftarTugas : list of list (parameter, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # tanggal, bulan : int (global, tanggal dan bulan hari ini)
    # batas : int (batas sisa hari untuk peringatan)
    # tugas_terdekat : list of list ([nama, sisa hari])
    # namaBulan : str
    # tugas : list
    # i : int (nomor urut peringatan)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    if len(daftarTugas) == 0:  # Jika daftar tugas masih kosong
        print("Daftar Tugas kamu masih kosong, Masukkan Tugas Terlebih Dahulu!")  # Beri tahu pengguna bahwa daftar masih kosong
        time.sleep(1)  # Beri jeda 1 detik
        masukanTugas()  # Minta pengguna memasukkan tugas terlebih dahulu
        time.sleep(2)  # Beri jeda 2 detik
    print()
    print("Berikut adalah Reminder untuk Kamu!")  # Tampilkan judul reminder
    print()
    batas = 3  # Batas peringatan: 3 hari
    print ("---PERINGATAN TUGAS MENDEKATI DEADLINE---")  # Tampilkan judul peringatan
    print()
    #mengetahui waktu saat program dijalankan    
    tugas_terdekat=[]  # Siapkan daftar tugas yang mendesak
    namaBulan = nentuinBulan(bulan)  # Ubah nomor bulan menjadi nama bulan
    print(f"Sekarang tanggal: {tanggal}, Bulan {namaBulan}")  # Tampilkan tanggal hari ini
    print()
    #membuat list tugas yang urgensinya tinggi
    for tugas in daftarTugas:  # Telusuri semua tugas
        if tugas[1] <= batas and StatusTugas[tugas[4]] == 0:  # Jika belum selesai dan sisa hari <= batas
            tugas_terdekat.append([tugas[0], tugas[1]])  # Masukkan ke daftar tugas mendesak

    if len(tugas_terdekat) == 0:  # Jika tidak ada tugas mendesak
        print(f"Tidak ada yang harus diselesaikan dalam waktu {batas} HARI ke depan")  # Tampilkan bahwa tidak ada tugas mendesak
    else:  # Jika ada tugas mendesak
    #menampilkan peringatan
        print(f"PERINGATAN! ADA {len(tugas_terdekat)} TUGAS YANG HARUS KAMU SELESAIKAN DALAM {batas} HARI : ")  # Tampilkan jumlah tugas mendesak
        i = 1  # Inisialisasi nomor urut peringatan
        for tugas in tugas_terdekat:  # Telusuri setiap tugas mendesak
            if tugas[1] < 0:  # Jika deadline sudah lewat
                print(f"{i}. Tugas {tugas[0]} SUDAH LEWAT {-tugas[1]} HARI. SEGERA SELESAIKAN!")  # Tampilkan peringatan terlambat
            elif tugas[1] == 0:  # Jika deadline hari ini
                print(f"{i}. DEADLINE Tugas {tugas[0]} HARI INI. SEGERA KERJAKAN SEKARANG!")  # Tampilkan peringatan deadline hari ini
            else:  # Jika deadline beberapa hari lagi
                print(f"{i}. DEADLINE Tugas {tugas[0]} {tugas[1]} HARI LAGI. SEGERA SELESAIKAN!")  # Tampilkan peringatan sisa hari
            i += 1  # Naikkan nomor urut
        print()
    return  # Selesai

def rekomendasiPengerjaan():
    # Program rekomendasiPengerjaan
    # Memberikan rekomendasi tugas yang dikerjakan hari ini sesuai jam yang tersedia.

    # Kamus
    # daftarTugas : list of list (global, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # belumSelesai : list of list (tugas yang belum selesai)
    # batasJam : float (jam yang tersedia hari ini)
    # urut : list of list (tugas belum selesai yang sudah terurut)
    # sisaJam : float (sisa jam yang belum dialokasikan)
    # tugas : list
    # nama : str
    # deadline : int
    # prioritas : int
    # estimasi : float
    # id : int (ID tugas)
    # porsi : float (jam yang dialokasikan untuk tugas)
    # ket : str (keterangan deadline)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Memberikan Rekomendasi Tugas yang harus dikerjakan hari ini
    global daftarTugas
    if len(daftarTugas) == 0:  # Jika daftar tugas masih kosong
        print("Daftar Tugas kamu masih kosong, Masukkan Tugas Terlebih Dahulu!")  # Beri tahu pengguna bahwa daftar masih kosong
        time.sleep(1)  # Beri jeda 1 detik
        masukanTugas()  # Minta pengguna memasukkan tugas terlebih dahulu
        time.sleep(2)  # Beri jeda 2 detik
    print() 
    time.sleep(1)
    belumSelesai = []  # Siapkan daftar tugas yang belum selesai
    for tugas in daftarTugas:  # Telusuri semua tugas
        if StatusTugas[tugas[4]] == 0:  # Jika tugas belum selesai
            belumSelesai.append(tugas)  # Masukkan ke daftar belum selesai
    if len(belumSelesai) == 0:  # Jika semua tugas sudah selesai
        print("Semua tugas sudah selesai, mantap!")  # Tampilkan bahwa semua tugas selesai
        return  # Hentikan program ini
    # urutkan: deadline terdekat dulu, kalau sama, prioritas tertinggi dulu
    print("Sekarang saya akan membuatkan rekomendasi pengerjaan untuk mu")  # Tampilkan pengantar rekomendasi
    print()
    batasJam =bacaFloat("Berapa jam kamu mau mengerjakan tugas hari ini?: ")  # Baca jam yang tersedia hari ini
    print()
    urut = mengurutkanTugas(belumSelesai)  # Urutkan tugas belum selesai
    print("Rekomendasi tugas yang dikerjakan hari ini:")  # Tampilkan judul rekomendasi
    print()
    sisaJam = batasJam  # Inisialisasi sisa jam
    for tugas in daftarTugas:  # Telusuri tugas sesuai urutan
        if tugas in urut:  # Hanya proses tugas yang belum selesai
            nama, deadline, prioritas, estimasi, id= tugas  # Ambil data tugas
            if sisaJam <= 0:  # Jika jam sudah habis
                break  # Hentikan pembagian jam
            porsi = min(estimasi, sisaJam)  # Tentukan jam yang dialokasikan untuk tugas ini
            sisaJam -= porsi  # Kurangi sisa jam

            if deadline < 0:  # Jika deadline sudah lewat
                ket = f"telat {-deadline} hari"  # Keterangan: telat
            elif deadline == 0:  # Jika deadline hari ini
                ket = "deadline hari ini"  # Keterangan: deadline hari ini
            else:  # Jika deadline masih beberapa hari lagi
                ket = f"deadline {deadline} hari lagi"  # Keterangan: sisa hari

            if porsi < estimasi:  # Jika jam tidak cukup, tugas hanya dicicil
                print(f"- Tugas {nama}: cicil {porsi:g} dari {estimasi} jam ({ket})")  # Tampilkan anjuran mencicil
                tugas[3] = round(estimasi - porsi, 1)  # Kurangi estimasi sesuai porsi yang dikerjakan
            else:  # Jika jam cukup, tugas selesai penuh
                print(f"- Tugas {nama}: {estimasi} jam ({ket})")  # Tampilkan tugas dikerjakan penuh
                tugas[3] = 0  # Estimasi tersisa menjadi 0
                StatusTugas[tugas[4]] = 1  # Tandai tugas selesai
    print()
    cetakTugas(daftarTugas)  # Cetak tabel tugas terbaru
    print(f"Total waktu: {batasJam - sisaJam:g} jam dari jatah {batasJam:g} jam")  # Tampilkan total waktu yang terpakai
    return  # Selesai

def rekomendasiNonAkademik(daftarTugas):
    # Program rekomendasiNonAkademik
    # Menilai apakah waktu luang pengguna cukup untuk mengerjakan tugas sekaligus mengikuti kegiatan non akademik.

    # Kamus
    # daftarTugas : list of list (parameter, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # namaKegiatan : str
    # waktuKegiatan : float (total jam kegiatan)
    # hariKegiatan : int (batas hari kegiatan)
    # waktuLuang : float (jam luang per hari)
    # tugasAktif : list of tuple (batas hari, jam) untuk tugas belum selesai
    # muatTanpa : bool (apakah tugas saja masih muat)
    # muatDengan : bool (apakah tugas dan kegiatan masih muat)
    # sisa : float (sisa jam pada titik paling ketat)
    # tugas : list

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Menilai apakah waktu luang cukup untuk tugas yang ada + kegiatan non akademik.
    # Syarat muat: untuk setiap deadline, total jam semua pekerjaan yang jatuh tempo
    # sampai hari itu tidak boleh melebihi (waktu luang per hari x jumlah hari sampai deadline).
    
    if len(daftarTugas) == 0:  # Jika daftar tugas masih kosong
        print("Daftar Tugas kamu masih kosong, Masukkan Tugas Terlebih Dahulu!")  # Beri tahu pengguna bahwa daftar masih kosong
        time.sleep(1)  # Beri jeda 1 detik
        masukanTugas()  # Minta pengguna memasukkan tugas terlebih dahulu
        time.sleep(2)  # Beri jeda 2 detik
    print()
    print("Berikut saran dari kami")  # Tampilkan pengantar saran
    print()
    namaKegiatan = input("Nama kegiatan: ")  # Baca nama kegiatan
    waktuKegiatan = bacaFloat("Berapa jam total kegiatannya?: ")  # Baca total jam kegiatan
    hariKegiatan = bacaInt("Kegiatan itu harus selesai/berlangsung dalam berapa hari ke depan?: ")  # Baca batas hari kegiatan
    waktuLuang = bacaFloat("Waktu luang kamu berapa jam per hari?: ")  # Baca waktu luang per hari

    # Daftar (batas hari, jam) hanya untuk tugas yang belum selesai
    tugasAktif = []  # Siapkan daftar tugas aktif
    for tugas in daftarTugas:  # Telusuri semua tugas
        if StatusTugas[tugas[4]] == 0:  # Jika tugas belum selesai
            tugasAktif.append((max(tugas[1], 1), tugas[3]))  # Simpan (batas hari, jam); deadline lewat dianggap 1 hari

    def cekMuat(daftar):
        # Program cekMuat
        # Memeriksa apakah seluruh pekerjaan muat dalam waktu luang pada setiap batas hari.

        # Kamus
        # daftar : list of tuple (parameter, pasangan (batas hari, jam))
        # waktuLuang : float (dari program rekomendasiNonAkademik)
        # kumulatif : float (total jam pekerjaan sampai titik saat ini)
        # sisaMin : float atau None (sisa jam terkecil)
        # batasHari : int
        # jam : float
        # sisa : float (waktu luang tersedia dikurangi kumulatif)
        # (nilai kembalian) : tuple (bool, float)

        # Algoritma
        # (dijelaskan pada komentar di samping setiap baris kode di bawah)
        # Mengembalikan (muat?, sisa jam pada titik paling ketat)
        daftar = sorted(daftar)  # Urutkan pekerjaan berdasarkan batas hari
        kumulatif = 0  # Inisialisasi total jam kumulatif
        sisaMin = None  # Inisialisasi sisa waktu terkecil
        for batasHari, jam in daftar:  # Telusuri setiap pekerjaan
            kumulatif += jam  # Tambahkan jam pekerjaan ke kumulatif
            sisa = waktuLuang * batasHari - kumulatif  # Hitung sisa waktu luang sampai batas hari ini
            if sisaMin is None or sisa < sisaMin:  # Jika ini sisa terkecil sejauh ini
                sisaMin = sisa  # Simpan sisa terkecil
        if sisaMin is None:  # Jika daftar kosong
            sisaMin = 0  # Anggap sisa waktu 0
        return sisaMin >= 0, sisaMin  # Kembalikan (muat atau tidak, sisa terkecil)

    print()
    muatTanpa, _ = cekMuat(tugasAktif)  # Cek apakah tugas saja masih muat
    muatDengan, sisa = cekMuat(tugasAktif + [(max(hariKegiatan, 1), waktuKegiatan)])  # Cek apakah tugas dan kegiatan masih muat

    if not muatTanpa:  # Jika tugas saja tidak muat
        print("Tugasmu saja sudah melebihi waktu luangmu.")  # Beri tahu tugas sudah melebihi waktu luang
        print("Sebaiknya jangan ikut", namaKegiatan)  # Sarankan tidak ikut kegiatan
        print("Lebih baik selesaikan tugasmu dulu")  # Sarankan menyelesaikan tugas dulu
    elif muatDengan:  # Jika tugas dan kegiatan sama-sama muat
        print("Kamu masih bisa ikut", namaKegiatan)  # Sarankan ikut kegiatan
        print(f"Sisa waktu luang: {sisa:.1f} jam")  # Tampilkan sisa waktu luang
    else:  # Jika tugas muat tetapi kegiatan tidak
        print("Sebaiknya jangan ikut", namaKegiatan)  # Sarankan tidak ikut kegiatan
        print(f"Waktu luangmu kurang sekitar {-sisa:.1f} jam")  # Tampilkan kekurangan waktu
        print("Lebih baik selesaikan tugasmu dulu")  # Sarankan menyelesaikan tugas dulu
    time.sleep(1)  # Beri jeda 1 detik
    return  # Selesai

def updateTugas():
    # Program updateTugas
    # Menerima laporan tugas yang sudah selesai dan memperbarui statusnya.

    # Kamus
    # daftarTugas : list of list (global, daftar tugas)
    # StatusTugas : dict (global, ID tugas -> status 0/1)
    # jumlahTugasSelesai : int (jumlah tugas yang dilaporkan selesai)
    # i : int (penghitung perulangan)
    # idTugas : int (ID tugas yang selesai)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    # Program menerima masukan dari user tugas mana saja yang sudah selesai
    # Lalu mengupdate status tugas tersebut, sehingga program akan menampilkan Sisa Tugas yang harus diselesaikan
    global daftarTugas
    if len(daftarTugas) == 0:  # Jika daftar tugas masih kosong
        print("Daftar Tugas kamu masih kosong, Masukkan Tugas Terlebih Dahulu!")  # Beri tahu pengguna bahwa daftar masih kosong
        time.sleep(1)  # Beri jeda 1 detik
        masukanTugas()  # Minta pengguna memasukkan tugas terlebih dahulu
        time.sleep(2)  # Beri jeda 2 detik
    print()
    print("Silahkan laporkan progress pengerjaan mu!")  # Tampilkan pengantar pelaporan progress
    print()
    cetakTugas(daftarTugas)  # Cetak daftar tugas saat ini
    
    jumlahTugasSelesai = bacaInt("Berapa jumlah tugas yang sudah anda selesaikan?: " )  # Baca jumlah tugas yang sudah selesai
    print()
    for i in range(jumlahTugasSelesai):  # Ulangi untuk setiap tugas yang selesai
        idTugas = bacaInt("ID tugas berapa yang anda sudah selesaikan? ")  # Baca ID tugas yang selesai
        if idTugas in StatusTugas:  # Jika ID ditemukan
            StatusTugas[idTugas] = 1  # Tandai tugas selesai
            print("Status tugas sudah berhasil diperbarui")  # Konfirmasi status berhasil diperbarui
        else:  # Jika ID tidak ditemukan
            print("ID tidak ditemukan" )  # Beri tahu bahwa ID tidak ditemukan
    daftarTugas = mengurutkanTugas(daftarTugas)  # Urutkan ulang daftar tugas
    return  # Selesai

def main():
    # Program main
    # Program utama: memilih profil pengguna lalu menampilkan menu fitur secara berulang sampai pengguna keluar.

    # Kamus
    # bebanTugas : int (global)
    # daftarTugas : list of list (global, daftar tugas)
    # batasJam : float (global)
    # pengali : float (global, pengali waktu sesuai profil)
    # fitur : list of str (global, daftar menu)
    # daftaFitur : str (satu menu pada daftar fitur)
    # pilihFitur : int (pilihan menu dari pengguna)

    # Algoritma
    # (dijelaskan pada komentar di samping setiap baris kode di bawah)
    global bebanTugas
    global daftarTugas
    global batasJam
    global pengali
    global fitur
    
    buffer()  # Cetak garis pembatas
    print("Hai, aku siap membantumu menyelesaikan tugasmu!")  # Tampilkan sapaan
    buffer()  # Cetak garis pembatas
    print()
    time.sleep(0.5)  # Beri jeda 0,5 detik
    print("Aku ingin tau kamu tipe nya seperti apa dalam mengerjakan tugas, Pilih yang paling sesuai ya!")  # Minta pengguna memilih profil
    time.sleep(0.5)  # Beri jeda 0,5 detik
    pengali = profil()  # Tentukan pengali waktu sesuai profil
    print()
    buffer()  # Cetak garis pembatas
    time.sleep(1)  # Beri jeda 1 detik
    while True:  # Ulangi menu sampai pengguna memilih Exit
        print()
        print("Silahkan pilih fitur yang kamu inginkan!")  # Tampilkan judul menu
        for daftaFitur in fitur:  # Tampilkan setiap menu fitur
            print(daftaFitur)
        print()
        pilihFitur = bacaInt("Kamu mau pilih fitur apa?(1-8): ")  # Baca pilihan fitur dari pengguna
        if pilihFitur == 1:  # Fitur 1: masukkan tugas
            time.sleep(1)
            masukanTugas()  # Jalankan masukanTugas
            time.sleep(1)
        elif pilihFitur == 2:  # Fitur 2: cek beban tugas
            time.sleep(1)
            caribebanTugas(daftarTugas)  # Jalankan caribebanTugas
            time.sleep(1)
        elif pilihFitur == 3:  # Fitur 3: rekomendasi penyelesaian tugas
            time.sleep(1)
            rekomendasiPengerjaan()  # Jalankan rekomendasiPengerjaan
            time.sleep(1)
        elif pilihFitur == 4:  # Fitur 4: rekomendasi non akademik
            time.sleep(1)
            rekomendasiNonAkademik(daftarTugas)  # Jalankan rekomendasiNonAkademik
            time.sleep(1)
        elif pilihFitur == 5:  # Fitur 5: cetak tugas
           time.sleep(1)
           cetakTugas(daftarTugas)  # Jalankan cetakTugas
           time.sleep(1)
        elif pilihFitur == 6:  # Fitur 6: peringatan
            time.sleep(1)
            peringatan(daftarTugas)  # Jalankan peringatan
            time.sleep(1)
        elif pilihFitur == 7:  # Fitur 7: melaporkan progress tugas
            time.sleep(1)
            updateTugas()  # Jalankan updateTugas
            time.sleep(1)
        elif pilihFitur == 8:  # Fitur 8: keluar
            break  # Keluar dari perulangan menu
        else:  # Jika pilihan tidak valid
            time.sleep(1)
            print("Input yang kamu masukan belum sesuai!")  # Tampilkan pesan kesalahan lalu ulangi
            print("Tolong perhatikan instruksi yang ada")
            time.sleep(1)

    buffer()  # Cetak garis pembatas penutup
    print()
    print("Terima kasih sudah menggunakan program ini!")  # Tampilkan ucapan terima kasih
    print("Tetap semangat menyelesaikan tugasnya!")  # Tampilkan pesan semangat
main()