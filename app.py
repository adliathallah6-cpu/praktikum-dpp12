from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan kantin")

# Membaca dataset dan hitung omzet penjualan kantin
data = pd.read_csv(
    Path(__file__).with_name("penjualan_kantin.csv"),
    parse_dates=["tanggal"]
)
data["omset"] = data["harga_satuan"] * data["jumlah"]
# Filter di sidebar
periode = st.sidebar.date_input(
    "pilih periode tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)


if len(periode) != 2:
    st.info("Silahkan pilih periode tanggal yang valid")
    st.stop()

data = data[data["tanggal"].dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("Tidak ada data penjualan pada periode ini")
    st.stop()

# Dua Metrik Utama: Omset dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omset = f"Rp {data['omset'].sum():,.0f}".replace(",", ".")

kolom1.metric("Omset Penjualan", omset)
kolom2.metric("Jumlah Penjualan", f"{data['jumlah'].sum()}unit")

# Grafik dan tabel penjualan
st.subheader("omset per hari")
st.line_chart(data.groupby("tanggal")["omset"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True) 