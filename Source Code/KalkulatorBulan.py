# Menggunakan modul bawaah Python, math, untuk melakukan kalkulasi kompleks yang tidak mungkin dilakukan tanpa modul eksternal
import math


# KAMUS
# FASE_BULAN:         nama-nama fase Bulan, tuple(string)
# PERIODE_FASE_BULAN: periode 1 fase bulan (hari), float
# KOORDINAT_ITB:      koordinat kampus Ganesha, Jatinangor, Cirebon, dan Jakarta (derajat), tuple(tuple(float, float))
# NAMA_KAMPUS:        nama-nama kampus ITB, tuple(string)
# C_JK:               koefisien integer polinomial abad Julian (D, F, l, l', Me, Ve, Ea, Ma, Ju, Sa), tuple(tuple(float, float, float, float, float))
# FAKTOR_CL:          faktor koreksi periode utama osilasi periodik bujur Bulan karena gangguan Matahari dan planet. Koefisien integer, amplitudo, dan offset (phi), tuple(tuple(tuple(float), float, float))
# FAKTOR_CL_AKSEN:    faktor koreksi periodik Poisson osilasi periodik bujur Bulan karena gangguan Matahari dan planet. Koefisien integer, amplitudo, dan offset (phi), tuple(tuple(tuple(float), float, float))
# FAKTOR_CB:          faktor koreksi periode utama osilasi periodik lintang Bulan karena gangguan Matahari dan planet. Koefisien integer, amplitudo, dan offset (phi), tuple(tuple(tuple(float), float, float))
# FAKTOR_CB_AKSEN:    faktor koreksi periode Poisson osilasi periodik lintang Bulan karena gangguan Matahari dan planet. Koefisien integer, amplitudo, dan offset (phi), tuple(tuple(tuple(float), float, float))
# detik:              detik kalkulasi (detik), int
# menit:              menit kalkulasi (menit), int
# jam:                jam kalkulasi (jam), int
# zona_waktu:         zona waktu lokal (jam), int
# hari:               hari kalkulasi (hari), int
# bulan:              bulan kalkulasi (bulan), int
# tahun:              tahun kalkulasi (tahun), int
# JD:                 tanggal Julian (hari), float
# J2000:              tanggal Julian ketika 11:58:55.816 GMT+0 1 Januari 2000 (hari), float
# JD_bulan_purnama:   tangga Julian Bulan purnama (hari), float
# T:                  abad Julian (cy), float
# CL:                 koreksi periode utama osilasi periodik bujur Bulan karena gangguan Matahari dan planet. (derajat), float
# C_aksen_L:          koreksi Poisson periodik karena ketidakteraturan lintasan orbital Bumi dan pergeseran posisi planet. (derajat cy^-1), float
# CB:                 koreksi periode utama osilasi periodik bujur Bulan karena gangguan Matahari dan planet. (derajat), float
# C_aksen_B:          koreksi Poisson periodik karena ketidakteraturan lintasan orbital Bumi dan pergeseran posisi planet. (derajat cy^-1), float
# L:                  librasi bujur (radian), float
# B:                  librasi lintang (radian), float
# eps:                inklinasi khatulistiwa (radian), float
# X:                  komponen x dari vektor posisi normal Bulan, float
# Y:                  komponen y dari vektor posisi normal Bulan, float
# Z:                  komponen z dari vektor posisi normal Bulan, float
# delta:              deklinasi (radian), float
# RA:                 asensio rekta (radian), float
# theta0:             waktu Sideres di Greenwich (derajat), float
# theta:              waktu Sideres lokal di bujur tertentu (derajat), float
# tau:                sudut jam lokal (radian), float
# elevation:          elevasi Bulan dari pengamat (derajat), float
# azimuth:            azimut Bulan dari pengamat (derajat), float
# fase:               fase bulan (hari), float
# indeks_fase:        nomor fase bulan, float


# KONSTANTA
FASE_BULAN = ("Bulan Baru", "Sabit Muda", "Kuartal Pertama", "Cembung Awal", "Bulan Purnama", "Cembung Akhir", "Kuartal Ketiga", "Sabit Tua")
PERIODE_FASE_BULAN = 29.53058770576
KOORDINAT_ITB = ((-6.89090, 107.61038), (-6.9333, 107.7767), (-6.6641, 108.4156), (-6.233611, 106.831944))
NAMA_KAMPUS = ("KAMPUS GANESHA", "KAMPUS JATINANGOR", "KAMPUS CIREBON", "KAMPUS JAKARTA")
C_JK = (
        # D: faktor elongasi rata-rata Bulan dari Matahari
        (297.850207531, 445267.111412406, -18.9600833e-4, 1.7795417e-6, -1.1689e-8),
        # F: selisih rata-rata bujur bulan dan rata-rata bujur naik Bulan
        (93.272099894, 483202.017490680, -36.67283139e-4, -0.30625833e-6, 0.168611e-6),
        # l: anomali rata-rata Bulan
        (134.96333415, 477198.867497725, 87.25712217e-4, 14.365133e-6, -7.081667e-6),
        # l': anomali rata-rata Matahari
        (357.529080097, 35999.050293583, -1.526291667e-4, 0.03531667e-6, -0.31191667e-6),
        # Me: rata-rata lintang heliosentrik Merkurius
        (252.250893589, 149474.071518076, 0, 0, 0),
        # Ve: rata-rata lintang heliosentrik Venus
        (181.979099561, 58519.212570546, 0, 0, 0),
        # Ea: rata-rata lintang heliosentrik Bumi
        (100.466427458, 36000.769746999, 0, 0, 0),
        # Ma: rata-rata lintang heliosentrik Mars
        (355.434345216, 19141.696237654, 0, 0, 0),
        # Ju: rata-rata lintang heliosentrik Jupiter
        (34.351494276, 3036.302602651, 0, 0, 0),
        # Sa: rata-rata lintang heliosentrik Saturnus
        (50.077472915, 1223.510592365, 0, 0, 0)
       )

FAKTOR_CL = [
    ([0, 0, 1, 0, 0, 0, 0, 0, 0, 0], 22639.58585, 0.0),      # l
    ([2, 0, -1, 0, 0, 0, 0, 0, 0, 0], 4586.43832, 0.0),      # 2D - l
    ([2, 0, 0, 0, 0, 0, 0, 0, 0, 0], 2369.91401, 0.0),       # 2D
    ([0, 0, 2, 0, 0, 0, 0, 0, 0, 0], 769.02579, 0.0),        # 2l
    ([0, 0, 0, 1, 0, 0, 0, 0, 0, 0], -666.44203, 0.0),       # l'
    ([0, 2, 0, 0, 0, 0, 0, 0, 0, 0], -411.59557, 0.0),       # 2F
    ([2, 0, -2, 0, 0, 0, 0, 0, 0, 0], 211.65489, 0.0),       # 2D - 2l
    ([2, 0, -1, 1, 0, 0, 0, 0, 0, 0], 205.44315, 0.0),       # 2D - l + l'
    ([2, 0, 1, 0, 0, 0, 0, 0, 0, 0], 191.95575, 0.0),        # 2D + l
    ([2, 0, 0, 1, 0, 0, 0, 0, 0, 0], 164.73458, 0.0),        # 2D + l'
    ([0, 0, 1, -1, 0, 0, 0, 0, 0, 0], 147.32645, 0.0),       # l - l'
    ([1, 0, 0, 0, 0, 0, 0, 0, 0, 0], -124.98810, 0.0),       # D
    ([0, 0, 1, 1, 0, 0, 0, 0, 0, 0], -109.38411, 0.0),       # l + l'
    ([2, -2, 0, 0, 0, 0, 0, 0, 0, 0], -55.17792, 0.0),       # 2D - 2F
    ([0, 2, 1, 0, 0, 0, 0, 0, 0, 0], -45.09981, 0.0),        # 2F + l
    ([0, 2, -1, 0, 0, 0, 0, 0, 0, 0], 39.53392, 0.0),        # 2F - l
    ([4, 0, -1, 0, 0, 0, 0, 0, 0, 0], 38.42974, 0.0),        # 4D - l
    ([0, 0, 3, 0, 0, 0, 0, 0, 0, 0], 36.12364, 0.0),         # 3l
    ([4, 0, -2, 0, 0, 0, 0, 0, 0, 0], 30.77250, 0.0),        # 4D - 2l
    ([2, 0, -1, -1, 0, 0, 0, 0, 0, 0], -28.39763, 0.0),      # 2D - l - l'
    ([2, 0, 0, -1, 0, 0, 0, 0, 0, 0], -24.35897, 0.0),       # 2D - l'
    ([1, 0, 1, 0, 0, 0, 0, 0, 0, 0], -18.58470, 0.0),        # D + l
    ([1, 0, 0, 1, 0, 0, 0, 0, 0, 0], 17.95479, 0.0),         # D + l'
    ([2, 0, 1, 1, 0, 0, 0, 0, 0, 0], 14.53001, 0.0),         # 2D + l + l'
    ([4, 0, 0, 0, 0, 0, 0, 0, 0, 0], 14.38700, 0.0),         # 4D
    ([0, 0, -1, 0, 0, 18, -16, 0, 0, 0], 14.27490, 211.79),  # Perturbasi Besar Venus
    ([2, 0, 2, 0, 0, 0, 0, 0, 0, 0], 14.14893, 0.0),         # 2D + 2l
    ([2, 0, -3, 0, 0, 0, 0, 0, 0, 0], 13.89903, 0.0),        # 2D - 3l
    ([0, 0, 2, -1, 0, 0, 0, 0, 0, 0], 9.76640, 0.0),         # 2l - l'
    ([2, -2, -1, 0, 0, 0, 0, 0, 0, 0], -9.36581, 0.0),       # 2D - 2F - l
    ([2, 0, -2, 1, 0, 0, 0, 0, 0, 0], 8.60575, 0.0),         # 2D - 2l + l'
    ([1, 0, -1, 0, 0, 0, 0, 0, 0, 0], -8.45333, 0.0),        # D - l
    ([0, 0, 0, 2, 0, 0, 0, 0, 0, 0], -7.48653, 0.0),         # 2l'
    ([0, 0, 2, 1, 0, 0, 0, 0, 0, 0], -7.33696, 0.0),         # 2l + l'
    ([2, 2, 0, 0, 0, 0, 0, 0, 0, 0], -6.38326, 0.0),         # 2D + 2F
    ([0, 0, 1, 0, 0, 18, -16, 0, 0, 0], 6.32200, 148.21),    # Perturbasi Venus
    ([2, 0, -1, 2, 0, 0, 0, 0, 0, 0], 5.74183, 0.0),         # 2D - l + 2l'
    ([0, 2, 2, 0, 0, 0, 0, 0, 0, 0], -4.37412, 0.0),         # 2F + 2l
    ([2, 0, 0, 2, 0, 0, 0, 0, 0, 0], 4.36830, 0.0),          # 2D + 2l'
    ([4, 0, -3, 0, 0, 0, 0, 0, 0, 0], 4.00942, 0.0),         # 4D - 3l
]

FAKTOR_CL_AKSEN = [
    ([0, 0, 0, 1, 0, 0, 0, 0, 0, 0], 1.67680, 0.0),          # l'
    ([2, 0, -1, 1, 0, 0, 0, 0, 0, 0], -0.51680, 0.0),        # 2D - l + l'
    ([2, 0, 0, 1, 0, 0, 0, 0, 0, 0], -0.41430, 0.0),         # 2D + l'
    ([0, 0, 1, -1, 0, 0, 0, 0, 0, 0], -0.37050, 0.0),        # l - l'
    ([0, 0, 1, 1, 0, 0, 0, 0, 0, 0], 0.27520, 0.0),          # l + l'
    ([0, 0, 0, 2, 0, 0, 0, 0, 0, 0], 0.03760, 0.0),          # 2l'
]

FAKTOR_CB = [
    ([0, 1, 0, 0, 0, 0, 0, 0, 0, 0], 18461.24001, 0.0),      # F (Inklinasi utama)
    ([0, 1, 1, 0, 0, 0, 0, 0, 0, 0], 1010.17538, 0.0),       # F + l
    ([0, 1, -1, 0, 0, 0, 0, 0, 0, 0], -999.69395, 0.0),      # F - l
    ([2, -1, 0, 0, 0, 0, 0, 0, 0, 0], 623.65378, 0.0),       # 2D - F (Penyimpangan periodik lintang)
    ([2, 1, -1, 0, 0, 0, 0, 0, 0, 0], 199.48312, 0.0),       # 2D + F - l
    ([2, -1, 1, 0, 0, 0, 0, 0, 0, 0], 166.57642, 0.0),       # 2D - F + l
    ([2, 1, 0, 0, 0, 0, 0, 0, 0, 0], 117.26101, 0.0),        # 2D + F
    ([0, 1, 2, 0, 0, 0, 0, 0, 0, 0], 61.91252, 0.0),         # F + 2l
    ([2, -1, -1, 0, 0, 0, 0, 0, 0, 0], 33.35920, 0.0),       # 2D - F - l
    ([0, 1, -2, 0, 0, 0, 0, 0, 0, 0], -31.76233, 0.0),       # F - 2l
    ([2, -1, 0, 1, 0, 0, 0, 0, 0, 0], 29.68899, 0.0),        # 2D - F + l'
    ([0, 1, 0, -1, 0, 0, 0, 0, 0, 0], 15.56633, 0.0),        # F - l'
    ([2, 1, -2, 0, 0, 0, 0, 0, 0, 0], 15.12138, 0.0),        # 2D + F - 2l
    ([0, 1, 0, 1, 0, 0, 0, 0, 0, 0], -12.09471, 0.0),        # F + l'
    ([2, 1, 1, 0, 0, 0, 0, 0, 0, 0], 9.21790, 0.0),          # 2D + F + l
    ([2, 1, -1, 1, 0, 0, 0, 0, 0, 0], 8.93836, 0.0),         # 2D + F - l + l'
    ([2, -1, 2, 0, 0, 0, 0, 0, 0, 0], 8.07152, 0.0),         # 2D - F + 2l
    ([4, -1, -1, 0, 0, 0, 0, 0, 0, 0], 6.46941, 0.0),        # 4D - F - l
    ([0, 3, 0, 0, 0, 0, 0, 0, 0, 0], -6.29811, 0.0),         # 3F
    ([2, -1, 0, -1, 0, 0, 0, 0, 0, 0], -5.66734, 0.0),       # 2D - F - l'
    ([1, 1, 0, 0, 0, 0, 0, 0, 0, 0], -5.36766, 0.0),         # D + F
    ([1, -1, 0, 0, 0, 0, 0, 0, 0, 0], 4.82867, 0.0),         # D - F
    ([0, 1, 1, -1, 0, 0, 0, 0, 0, 0], 4.78752, 0.0),         # F + l - l'
    ([0, 1, -1, -1, 0, 0, 0, 0, 0, 0], -4.64610, 0.0),       # F - l - l'
    ([0, 1, 3, 0, 0, 0, 0, 0, 0, 0], 3.98130, 0.0),          # F + 3l
    ([0, 1, 1, 1, 0, 0, 0, 0, 0, 0], -3.65842, 0.0),         # F + l + l'
    ([0, 1, -1, 1, 0, 0, 0, 0, 0, 0], 3.55320, 0.0),         # F - l + l'
    ([4, -1, 0, 0, 0, 0, 0, 0, 0, 0], 3.01241, 0.0),         # 4D - F
    ([2, 1, 0, 1, 0, 0, 0, 0, 0, 0], 2.95610, 0.0),          # 2D + F + l'
    ([2, -1, -2, 0, 0, 0, 0, 0, 0, 0], 2.71450, 0.0),        # 2D - F - 2l
]

FAKTOR_CB_AKSEN = [
    ([2, -1, 0, 1, 0, 0, 0, 0, 0, 0], -0.07470, 0.0),        # 2D - F + l'
    ([0, 1, 0, -1, 0, 0, 0, 0, 0, 0], -0.03910, 0.0),        # F - l'
    ([0, 1, 0, 1, 0, 0, 0, 0, 0, 0], 0.03040, 0.0),          # F + l'
    ([2, 1, -1, 1, 0, 0, 0, 0, 0, 0], -0.02250, 0.0),        # 2D + F - l + l'
]

# FUNGSI
def hitung_waktu_universal(jam, zona_waktu) -> float:
    """Mengubah waktu lokal ke waktu universal (UT/UTC/GMT+0).

    Args:
        jam (float): Jam lokal.
        zona_waktu (float): Zona waktu.

    Returns:
        float: Jam di Meridian Utama Greenwich.
    """

    return jam - zona_waktu

def ubah_ke_jam(jam, menit, detik) -> float:
    """Mengubah jam, menit, detik ke format jam desimal.

    Args:
        jam (float): Jam yang ingin diubah.
        menit (float): Menit yang ingin diubah.
        detik (float): Detik yang ingin diubah.

    Returns:
        float: Jam dalam format jam desimal.
    """

    return jam + menit / 60 + detik / 3600

def ubah_ke_DMS(jam) -> tuple[float, float, float]:
    """Mengubah format jam desimal ke format jam DMS (derajat, menit, sekon).

    Args:
        jam (float): Format jam desimal.

    Returns:
        tuple[float, float, float]: Jam desimal dalam format DMS.
    """

    derajat = 0
    menit = 0
    sekon = 0

    jam *= 15

    derajat = jam // 1

    jam *= 60
    
    menit = jam // 1

    jam *= 60

    sekon = jam

    return derajat, menit, sekon

def hitung_tanggal_julian(detik, menit, jam, zona_waktu, tanggal, bulan, tahun) -> float:
    """Mengubah waktu lokal ke waktu universal (UT/UTC/GMT+0)

    Args:
        jam (float): Jam lokal.
        zona_waktu (float): Zona waktu.

    Returns:
        float: Jam di Meridian Utama Greenwich.
    """

    jam_universal = hitung_waktu_universal(jam, zona_waktu)

    if jam_universal < 0:
        jam_universal += 24
        tanggal -= 1
    elif jam_universal >= 24:
        jam_universal -= 24
        tanggal += 1

    if bulan <= 2:
        bulan += 12
        tahun -= 1

    return (365.25 * tahun) // 1 + (30.6001 * (bulan + 1)) // 1 - 15 + 1720996.5 + tanggal + ubah_ke_jam(jam_universal, menit, detik) / 24

def perkalian_matriks(a, b) -> list[list[float]]:
    """Mengalikan 2 matriks.

    Args:
        a (list[list[float]]): Matriks A.
        b (list[list[float]]): Matriks B.

    Returns:
        list[list[float]]: Hasil perkalian matriks A dan B.
    """

    hasil = []

    for i in range(len(a)): # row
        row = []
        for j in range(len(b[0])): # column
            num = 0
            for k in range(len(b)):
                num += a[i][k] * b[k][j]
            row.append(num)

        hasil.append(row)

    return hasil

def kalkulasi_deret(daftar_faktor, daftar_koefisien, waktu) -> float:
    """Kalkulasi hasil penjumlahan deret Poisson periodik koordinat Bulan.

    Args:
        daftar_faktor (list[list[float], float, float]): List yang memuat list koefisien integer, amplitudo, dan offset (phi).
        daftar_koefisien (list[list[float, float, float, float, float]]): List yang memuat faktor koefisien integer yang bergantung pada waktu.
        waktu (float): Abad Julian.

    Returns:
        float: Hasil penjumlahan deret Poisson periodik koordinat Bulan.
    """

    a = 0

    for i in range(len(daftar_faktor)):
        jumlah_sudut = 0

        amplitudo = daftar_faktor[i][1] / 3600

        for j in range(len(daftar_koefisien[0])):
            penjumlahan = 0
            for k in range(len(daftar_koefisien)):
                penjumlahan += daftar_faktor[i][0][k] * daftar_koefisien[k][j]

            if j == 0:
                penjumlahan = (penjumlahan + daftar_faktor[i][2]) % 360

            jumlah_sudut += penjumlahan * waktu ** (j)

        a += amplitudo * math.sin(math.radians(jumlah_sudut))

    return a

def pisah(teks = "") -> None:
    """Memberikan teks hiasan untuk memudahkan pembacaan dengan memberikan garis pemisah.

    Args:
        teks (string): Teks untuk disisipkan di tengah.
    """

    print("-" * 15 + " " * 3 + teks + " " * 3 + "-" * 15)

def print_ascii_bulan(fasa, menyala_dari_kanan=False) -> None:
    """Mencetak gambar ASCII fasa bulan. Simbol # digunakan untuk menunjukkan terang.

    Args:
        fasa (int): Fasa bulan.
        menyala_dari_kanan (bool): Apakah Bulan mulai terang dari kanan?
    """

    level = [0, 2, 5, 7, 9, 2, 5, 7, 9]

    total_fasa = 9

    if menyala_dari_kanan:
        fasa = total_fasa - fasa - 1

    a = level[fasa]

    b = a // 2
    if a / 2 > b:
        b += 1

    ascii_kiri = "#" if fasa <= 4 else " "
    ascii_kanan = " " if fasa <= 4 else "#"

    print("   .---.")
    print(f" .'{ascii_kiri * b}{ascii_kanan * (5-b)}'.")
    print(f"/{ascii_kiri * a}{ascii_kanan * (total_fasa - a)}\\")
    print(f"|{ascii_kiri * a}{ascii_kanan * (total_fasa - a)}|")
    print(f"\\{ascii_kiri * a}{ascii_kanan * (total_fasa - a)}/")
    print(f" '.{ascii_kiri * b}{ascii_kanan * (5-b)}.'")
    print("   `''''")

# Cetak nama kampus dan nomor untuk dipilih
for i in range(4):
    print(f"({i + 1}) {NAMA_KAMPUS[i]}")

# Input opsi koordinat
opsi_kampus = input("Masukkan nomor kampus untuk mencari posisi bulan di kampus tersebut, input selain itu untuk memasukkan koordinat secara manual: ")

# Bujur dan lintang untuk digunakan dalam perhitungan
latitude = 0
longitude = 0

# Cek apakah penggunam emasukkan posisi kampus atau koordinat manual
valid = False
if opsi_kampus in ("1", "2", "3", "4"): # Pengguna memilih kampus
    opsi_kampus = int(opsi_kampus) - 1 # Off-by-one error
    latitude, longitude = KOORDINAT_ITB[opsi_kampus]
    valid = True
else: # Pengguna memilih input koordinat manual
    latitude = float(input("Masukkan derajat lintang (utara positif, selatan negatif): "))
    longitude = float(input("Masukkan derajat bujur (timur positif, barat negatif): "))

# Memasukkan data waktu dan tanggal
detik = int(input("Masukkan detik: "))
menit = int(input("Masukkan menit: "))
jam = int(input("Masukkan jam: "))
zona_waktu = int(input("Masukkan zona waktu (angka positif/negatif saja): "))
tanggal = int(input("Masukkan tanggal: "))
bulan = int(input("Masukkan bulan: "))
tahun = int(input("Masukkan tahun: "))


# Perhitungan tanggal Julian
JD = hitung_tanggal_julian(detik, menit, jam, zona_waktu, tanggal, bulan, tahun)
J2000 = hitung_tanggal_julian(55.816, 58, 11, 0, 1, 1, 2000)
JD_bulan_purnama = hitung_tanggal_julian(0, 3, 10, 0, 3, 1, 2026)
JDE = JD + 69.4 / 86400.0
T = (JDE - J2000) / 36525


# Perhitungan koordinat ekliptikal bulan
# Kalkulasi CL, C'L, CB, dan C'B yang akan digunakan untuk menghitung B dan L
CL = kalkulasi_deret(FAKTOR_CL, C_JK, T)
C_aksen_L = kalkulasi_deret(FAKTOR_CL_AKSEN, C_JK, T)
CB = kalkulasi_deret(FAKTOR_CB, C_JK, T)
C_aksen_B = kalkulasi_deret(FAKTOR_CB_AKSEN, C_JK, T)

# Kalkulasi L dan B
L = math.radians(((218.316634897222 + 481267.881161438 * T - 0.00159455422 * T**2 + T**3 / 554273.0 - T**4 / 54722058.0) % 360 + CL + C_aksen_L * T) % 360)
B = math.radians((CB + C_aksen_B * T) % 360)


# Konversi lintang (B) dan bujur (L) ekliptikal ke asensio rekta (RA) dan deklinasi (delta)
# konstanta epsilon berasal dari sistem konstanta astronomi IAU 1976 oleh J.H. Lieske, terutama pada Epoch baseline dan Secular Precession Polynomial
eps = math.radians(ubah_ke_jam(23, 26, 21.448) - (46.815 * T + 0.00059 * T ** 2 - 0.001813 * T ** 3) / 3600)

X = math.cos(B) * math.cos(L)
Y = math.cos(eps) * math.cos(B) * math.sin(L) - math.sin(eps) * math.sin(B)
Z = math.sin(eps) * math.cos(B) * math.sin(L) + math.cos(eps) * math.sin(B)
R = math.sqrt(1 - Z ** 2)

delta = math.radians((180 / math.pi) * math.atan2(Z, R))
RA = (24 / math.pi) * math.atan2(Y, (X+R))

# Hitung Waktu Sideres di Greenwich
theta0 = (280.46061837 + 360.98564736629 * (JD - J2000) + 0.000387933 * T**2 - T**3 / 38710000) % 360

# Waktu Sideres lokal di bujur
theta = (theta0 + longitude) % 360

# Sudut jam lokal
tau = math.radians((theta - RA * 15) % 360)


# Ubah hasil ke koordinat cakrawala
elevation = math.degrees(math.asin(math.sin(math.radians(latitude)) * math.sin(delta) + math.cos(math.radians(latitude)) * math.cos(delta) * math.cos(tau)))
azimuth = math.degrees(math.atan2(-math.sin(tau), math.cos(math.radians(latitude)) * math.tan(delta) - math.sin(math.radians(latitude)) * math.cos(tau)))


# Menghitung hari fase Bulan
fase = ((JD - JD_bulan_purnama) % PERIODE_FASE_BULAN)

# Menghitung kategori fase Bulan
indeks_fase = 0
if fase >= 1:
    indeks_fase = 1
elif fase >= 6.38264692644001:
    indeks_fase = 2
elif fase >= 8.38264692644:
    indeks_fase = 3
elif fase >= 13.76529385288:
    indeks_fase = 4
elif fase >= 15.76529385288:
    indeks_fase = 5
elif fase >= 21.14794077932:
    indeks_fase = 6
elif fase >= 23.14794077932:
    indeks_fase = 7
elif fase >= 28.53058770576:
    indeks_fase = 8
elif fase >= 29.53058770576:
    indeks_fase = 0

# Output hasil
print(f"Menghitung posisi bulan untuk tanggal {tanggal:02d}-{bulan:02d}-{tahun:02d} pukul {jam:02d}:{menit:02d}:{detik:02d} GMT{"+" if zona_waktu >= 0 else "-"}{zona_waktu:02d}")
print(f"Untuk posisi lintang {latitude}° dan bujur {longitude}°" + f" ({NAMA_KAMPUS[opsi_kampus]})" if valid else "")
pisah("Hitung waktu Julian")
print(f"JD: {JD} hari")
print(f"JDE: {JDE} hari")
print(f"T: {T} cy")
pisah("Perhitungan Astronomi")
pisah("Hitung Koordinat Ekliptikal Bulan")
print(f"CL: {CL}°")
print(f"C'L: {C_aksen_L}°/cy")
print(f"CB: {CB}°")
print(f"C'B: {C_aksen_B}°/cy")
print(f"Librasi bujur: {math.degrees(L)}°")
print(f"Librasi lintang: {math.degrees(B)}°")
pisah("Ubah Koordinat Ekliptikal ke Koordinat Ekuator")
print(f"Epsilon: {math.degrees(eps)}°")
print(f"Deklinasi: {math.degrees(delta)}°")
print("Asensio rekta: {}°{}'\"{}".format(*ubah_ke_DMS(RA)))
pisah("Hitung Waktu Sideris di Greenwich")
print(f"θ0: {theta0}°")
pisah(f"Hitung Waktu Sideris Lokal di Bujur {longitude}°")
print(f"θ: {theta}°")
pisah(f"Hitung Sudut Waktu Lokal")
print(f"τ: {math.degrees(tau)}°")
pisah(f"Hasil Akhir Kalkulasi Posisi Bulan")
print(f"Bulan berada pada elevasi {elevation}° dan sedang {'naik' if math.degrees(tau) > 180 else 'turun'} ")
print(f"Bulan berada pada sudut {azimuth}° dari utara")
pisah(f"Fase Bulan")
print(f"Bulan berada pada fase {FASE_BULAN[indeks_fase]}")
print_ascii_bulan(indeks_fase, latitude > 0)
