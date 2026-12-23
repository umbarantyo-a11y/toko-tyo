import json
import urllib.parse
import streamlit as st

# GANTI nomor ini pakai nomor WA toko kamu, format 62 di depan
NOMOR_WA = "6289516879137"

st.set_page_config(page_title="Toko Tyo", page_icon="🛒", layout="wide")
st.title("🛒 Toko Tyo")
st.caption("Katalog barang, harga, dan stok. Klik tombolnya buat pesan lewat WhatsApp.")

with open("barang.json", "r", encoding="utf-8") as f:
    barang = json.load(f)

cari = st.text_input("🔍 Cari barang...", placeholder="Contoh: indomie, kopi, sabun")

daftar = {
    nama: data for nama, data in barang.items()
    if cari.lower() in nama.lower()
}

if not daftar:
    st.warning("Barang tidak ditemukan.")

kolom = st.columns(3)

for i, (nama, data) in enumerate(daftar.items()):
    harga, stok = data[0], data[1]
    harga_teks = f"Rp{harga:,}".replace(",", ".")

    with kolom[i % 3]:
        with st.container(border=True):
            st.subheader(nama)
            st.markdown(f"### {harga_teks}")

            if stok > 0:
                st.success(f"Stok: {stok}")
                pesan = urllib.parse.quote(f"Halo Toko Tyo, saya mau pesan {nama} ({harga_teks}). Masih ada?")
                st.link_button("💬 Pesan via WhatsApp", f"https://wa.me/{NOMOR_WA}?text={pesan}", use_container_width=True)
            else:
                st.error("Stok habis")
                st.button("Stok Habis", disabled=True, use_container_width=True, key=nama)
