import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =================================================================
# IDENTITAS & CONFIG HALAMAN
# =================================================================
st.set_page_config(page_title="Kalkulator Bunga Majemuk & Investasi", layout="wide", initial_sidebar_state="expanded")

st.title("📊 Kalkulator Bunga Majemuk & Simulasi Investasi")
st.subheader("Mata Kuliah: Matematika Keuangan")
st.markdown("---")

# =================================================================
# SIDEBAR - INPUT PARAMETER
# =================================================================
st.sidebar.header("⚙️ Parameter Investasi")

# Pilihan Mode Input
mode = st.sidebar.radio("Pilih Mode Simulasi:", ["Sekali Investasi (Modal Awal Saja)", "Investasi Rutin (Anuitas)"])

# Input Finansial
modal_awal = st.sidebar.number_input("Modal Awal (Rp):", min_value=0, value=10000000, step=500000)

kontribusi = 0
if mode == "Investasi Rutin (Anuitas)":
    kontribusi = st.sidebar.number_input("Kontribusi Rutin per Bulan (Rp):", min_value=0, value=500000, step=50000)

suku_bunga_tahunan = st.sidebar.slider("Suku Bunga / Imbal Hasil Tahunan (%):", min_value=0.0, max_value=30.0, value=8.5, step=0.1)
durasi_tahun = st.sidebar.slider("Durasi Investasi (Tahun):", min_value=1, max_value=50, value=10)

# Pilihan Frekuensi Penggabungan Bunga (Compounding Frequency)
frekuensi_opsi = {
    "Bulanan (12x setahun)": 12,
    "Triwulanan (4x setahun)": 4,
    "Semesteran (2x setahun)": 2,
    "Tahunan (1x setahun)": 1
}
frekuensi_pilihan = st.sidebar.selectbox("Frekuensi Penggabungan Bunga:", list(frekuensi_opsi.keys()))

# =================================================================
# PERHITUNGAN MATEMATIKA KEUANGAN
# =================================================================
total_bulan = durasi_tahun * 12
r_bulanan = (suku_bunga_tahunan / 100) / 12

data_simulasi = []
saldo_berjalan = modal_awal
total_setoran = modal_awal

# Loop perhitungan simulasi bulan demi bulan
for bulan in range(0, total_bulan + 1):
    tahun_ke = bulan / 12
    
    if bulan > 0:
        # Tambahkan bunga majemuk bulanan
        bunga_bulan_ini = saldo_berjalan * r_bulanan
        saldo_berjalan += bunga_bulan_ini
        
        # Jika memilih mode anuitas rutin, tambahkan setoran bulanan
        if mode == "Investasi Rutin (Anuitas)":
            saldo_berjalan += kontribusi
            total_setoran += kontribusi
            
    total_bunga = saldo_berjalan - total_setoran
    
    # Ambil data setiap kelipatan tahunan untuk dimasukkan ke tabel hasil
    if bulan % 12 == 0 or bulan == total_bulan:
        data_simulasi.append({
            "Tahun": int(np.ceil(tahun_ke)),
            "Total Setoran (Rp)": round(total_setoran),
            "Akumulasi Bunga (Rp)": round(total_bunga if total_bunga > 0 else 0),
            "Total Saldo Akhir (Rp)": round(saldo_berjalan)
        })

df_hasil = pd.DataFrame(data_simulasi).drop_duplicates(subset=["Tahun"], keep="last").reset_index(drop=True)

# =================================================================
# DASHBOARD UTAMA - KARTU METRIK
# =================================================================
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="💰 Total Investasi (Setoran)", value=f"Rp {total_setoran:,.0f}")
with col2:
    st.metric(label="📈 Total Keuntungan Bunga", value=f"Rp {saldo_berjalan - total_setoran:,.0f}")
with col3:
    st.metric(label="🚀 Nilai Akhir Investasi", value=f"Rp {saldo_berjalan:,.0f}")

st.markdown("---")

# =================================================================
# VISUALISASI - GRAFIK PERTUMBUHAN MATEMATIKA KEUANGAN
# =================================================================
st.subheader("📈 Grafik Pertumbuhan Investasi")

fig, ax = plt.subplots(figsize=(10, 5))
# Membuat diagram batang bertumpuk (stacked bar chart)
ax.bar(df_hasil["Tahun"], df_hasil["Total Setoran (Rp)"], label="Total Uang Disetor", color="#1f77b4")
ax.bar(df_hasil["Tahun"], df_hasil["Akumulasi Bunga (Rp)"], bottom=df_hasil["Total Setoran (Rp)"], label="Keuntungan Bunga Majemuk", color="#2ca02c")

ax.set_xlabel("Tahun Ke-")
ax.set_ylabel("Nilai Dana (Rupiah)")
ax.set_title("Efek Bunga Majemuk (The Power of Compounding)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)

st.pyplot(fig)

# =================================================================
# TABEL DETAIL ITERASI
# =================================================================
st.markdown("---")
st.subheader("📋 Tabel Riwayat Pertumbuhan Dana")

# Format mata uang Rupiah agar tabel rapi dan mudah dibaca dosen
df_tampil = df_hasil.copy()
df_tampil["Total Setoran (Rp)"] = df_tampil["Total Setoran (Rp)"].map("Rp {:,}".format)
df_tampil["Akumulasi Bunga (Rp)"] = df_tampil["Akumulasi Bunga (Rp)"].map("Rp {:,}".format)
df_tampil["Total Saldo Akhir (Rp)"] = df_tampil["Total Saldo Akhir (Rp)"].map("Rp {:,}".format)

st.dataframe(df_tampil, use_container_width=True)

# =================================================================
# PENGERTIAN & RUMUS MATEMATIKA KEUANGAN
# =================================================================
st.markdown("---")
with st.expander("📚 Pelajari Rumus Matematika Keuangan yang Digunakan"):
    st.markdown("""
    ### 1. Rumus Bunga Majemuk (Single Deposit)
    Apabila Anda hanya menabung sekali di awal tanpa menyetor lagi, rumusnya adalah:
    $$A = P \\left(1 + \\frac{r}{n}\\right)^{nt}$$
    
    ### 2. Rumus Anuitas / Investasi Rutin (Future Value of Annuity)
    Jika Anda melakukan setoran rutin setiap bulan, dana akumulasinya dihitung menggunakan rumus:
    $$A = PMT \\times \\frac{\\left(1 + i\\right)^m - 1}{i}$$
    
    **Keterangan Variabel:**
    * **$A$** = Nilai Akhir Investasi (*Future Value*)
    * **$P$** = Modal Awal (*Principal*)
    * **$r$** = Suku Bunga Tahunan (*Annual Interest Rate*)
    * **$n$** = Frekuensi Penggabungan Bunga per Tahun
    * **$t$** = Durasi dalam Tahun
    * **$PMT$** = Nilai Setoran Rutin (*Periodical Payment*)
    * **$i$** = Suku Bunga per Periode Setoran ($r / 12$)
    * **$m$** = Total Frekuensi Setoran ($t \\times 12$)
    """)