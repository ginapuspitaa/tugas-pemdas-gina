import pandas as pd

# Membuat DataFrame dari file CSV
# (TANPA iterrows)

df = pd.read_csv("jumlah_sampah_yang_ditangani_kabupatenkota_data.csv")

print("Data awal dari file jumlah_sampah_yang_ditangani_kabupatenkota_data.csv")
print(df.head())


# SOAL 2
# Menghitung total produksi sampah
# seluruh Kab/Kota untuk tahun tertentu
# (PAKAI iterrows)

tahun_target = 2019
total_sampah_tahun = 0

for index, row in df.iterrows():
    if row["tahun"] == tahun_target:
        total_sampah_tahun += row["jumlah_sampah"]

print(f"\nTotal produksi sampah Jawa Barat tahun {tahun_target}: {total_sampah_tahun} ton")

# SOAL 3
# Menjumlahkan data per TAHUN
# (PAKAI iterrows)

total_per_tahun = {}

for index, row in df.iterrows():
    tahun = row["tahun"]
    jumlah = row["jumlah_sampah"]

    if tahun in total_per_tahun:
        total_per_tahun[tahun] += jumlah
    else:
        total_per_tahun[tahun] = jumlah

df_total_per_tahun = pd.DataFrame(
    list(total_per_tahun.items()),
    columns=["tahun", "total_sampah"]
)

print("\nTotal sampah per tahun:")
print(df_total_per_tahun)

# SOAL 4
# Menjumlahkan data per Kabupaten/Kota per Tahun
# (PAKAI iterrows)
total_per_kota_tahun = {}

for index, row in df.iterrows():
    key = (row["nama_kabupaten_kota"], row["tahun"])
    jumlah = row["jumlah_sampah"]

    if key in total_per_kota_tahun:
        total_per_kota_tahun[key] += jumlah
    else:
        total_per_kota_tahun[key] = jumlah

df_total_per_kota_tahun = pd.DataFrame(
    [(k[0], k[1], v) for k, v in total_per_kota_tahun.items()],
    columns=["nama_kabupaten_kota", "tahun", "total_sampah"]
)

print("\nTotal sampah per Kabupaten/Kota per tahun:")
print(df_total_per_kota_tahun)

# EXPORT HASIL AKHIR KE CSV & EXCEL
df_total_per_tahun.to_csv("total_sampah_per_tahun.csv", index=False)
df_total_per_kota_tahun.to_csv("total_sampah_per_kota_tahun.csv", index=False)

df_total_per_tahun.to_excel("total_sampah_per_tahun.xlsx", index=False)
df_total_per_kota_tahun.to_excel("total_sampah_per_kota_tahun.xlsx", index=False)

print("\nExport CSV dan Excel berhasil.")
