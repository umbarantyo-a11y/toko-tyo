import json
import urllib.parse
import streamlit as st 
import os
import re

NOMOR_WA = "6289516879137"

def cari_foto(nama):
    slug = re.sub(r"[^a-z0-9]+", "-", nama.lower()).strip("-")
    for ext in [".jpg", ".jpeg", ".png", ".webp"]:
        path = f"foto/{slug}{ext}"
        if os.path.exists(path):
            return path
    return None


st.set_page_config(page_title="Toko Tyo", page_icon="🛒", layout="wide")
st.image("banner.jpeg", use_container_width=True)
st.markdown("""
<style>
.header {
    background: linear-gradient(135deg, #ff7a00, #ffb800);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 18px;
}
.header h1 { font-size: 44px; margin: 0; }
.header p { font-size: 17px; margin: 6px 0 0 0; }
[data-testid="stImage"] img { height: 180px; width: 100%; object-fit: contain; background: white; border-radius: 12px; }
[data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:first-child img { height: auto !important; object-fit: cover !important; }
</style>
<div class="header">
    <h1>🛒 TOKO TYO</h1>
    <p>📍 Jl. Raya Babelan, Bekasi &nbsp;|&nbsp; 🕖 Buka tiap hari 07.00 - 21.00 WIB</p>
    <p>Lihat harga & stok, klik tombolnya, langsung pesan via WhatsApp!</p>
</div>
""", unsafe_allow_html=True)

with open("barang.json", "r", encoding="utf-8") as f:
    barang = json.load(f)

KATEGORI = {
    "🍜 Makanan & Snack": ["indomie", "mie", "biskuit", "roti", "snack", "kerupuk", "coklat", "permen", "beng", "cimol", "taro", "chitato", "silverqueen", "wafer", "keripik", "pop mie"],
    "☕ Minuman": ["kopi", "teh", "aqua", "susu", "minuman", "sirup", "jus", "minerale", "good day"],
    "🍚 Sembako": ["beras", "minyak", "gula", "telur", "tepung", "garam", "kecap", "saos", "sambal"],
    "🧼 Rumah Tangga": ["sabun", "shampoo", "shampo", "deterjen", "odol", "sikat", "tisu", "pewangi", "sunlight", "rinso"],

}

def kategori_dari(nama):
    n = nama.lower()
    for kat, kata in KATEGORI.items():
        if any(k in n for k in kata):
            return kat
    return "📦 Lainnya"

def ikon_dari(nama):
    n = nama.lower()
    ikon = {
        "indomie": "🍜", "mie": "🍜", "kopi": "☕", "teh": "🍵",
        "aqua": "💧", "minerale": "💧", "good day": "☕", "susu": "🥛",
        "beras": "🍚", "minyak": "🛢️", "telur": "🥚", "gula": "🍬",
        "sabun": "🧼", "shampo": "🧴", "biskuit": "🍪", "roti": "🍞",
        "kecap": "🍶", "beng": "🍫", "silverqueen": "🍫", "cimol": "🍡",
        "taro": "🍟", "chitato": "🍟",
    }
    
    for kata, emoji in ikon.items():
        if kata in n:
            return emoji
    return "📦"
if "keranjang" not in st.session_state:
    st.session_state.keranjang = {}

def tambah(nama):
    st.session_state.keranjang[nama] = st.session_state.keranjang.get(nama, 0) + 1
kol1, kol2, kol3 = st.columns([2, 1, 1])
with kol1:
    cari = st.text_input("🔍 Cari barang", placeholder="Contoh: indomie, kopi, sabun")
with kol2:
    pilihan_kat = st.selectbox("Kategori", ["Semua"] + list(KATEGORI.keys()) + ["📦 Lainnya"])
with kol3:
   
    urut = st.selectbox("Urutkan", ["Nama A-Z", "Harga termurah", "Harga termahal"])

daftar = []
for nama, data in barang.items():
    if cari.lower() not in nama.lower():
        continue
    if pilihan_kat != "Semua" and kategori_dari(nama) != pilihan_kat:
        continue
    daftar.append((nama, data[0], data[1]))
   
if urut == "Harga termurah":
    daftar.sort(key=lambda x: x[1])
elif urut == "Harga termahal":
    daftar.sort(key=lambda x: x[1], reverse=True)
else:
    daftar.sort(key=lambda x: x[0].lower())
st.divider()

    
with st.sidebar:
    st.image("logo.jpeg", use_container_width=True)
    st.divider()
    st.subheader("🛒 Keranjang")

    if not st.session_state.keranjang:
        st.caption("Masih kosong")
    else:
        total = 0
        baris = []
        for nama, qty in st.session_state.keranjang.items():
            harga = barang[nama][0]
            total += harga * qty
            baris.append(f"- {nama} x{qty} = Rp{harga*qty:,}".replace(",", "."))
            st.write(f"{nama} x{qty}")
        st.markdown(f"### Total: Rp{total:,}".replace(",", "."))
        pesan = urllib.parse.quote("Halo Toko Tyo, saya mau pesan:\n" + "\n".join(baris) + f"\nTotal: Rp{total:,}".replace(",", "."))
        st.link_button("💬 Checkout via WhatsApp", f"https://wa.me/{NOMOR_WA}?text={pesan}", use_container_width=True)
        if st.button("Kosongkan", use_container_width=True):
            st.session_state.keranjang = {}
            st.rerun()
st.caption(f"Menampilkan {len(daftar)} barang")

if not daftar:
    st.warning("Barang tidak ditemukan. Coba kata lain ya.")

kolom = st.columns(3)
for i, (nama, harga, stok) in enumerate(daftar):
    harga_teks = f"Rp{harga:,}".replace(",", ".")
    with kolom[i % 3]:
        with st.container(border=True):
            foto = cari_foto(nama)
            if foto:
                st.image(foto, use_container_width=True)
            st.markdown(f"## {ikon_dari(nama)} {nama}")
            st.caption(kategori_dari(nama))
            st.markdown(f"### {harga_teks}")
            st.button("＋ Keranjang", key=f"add-{nama}", disabled=stok <= 0, on_click=tambah, args=(nama,), use_container_width=True)
            if stok <= 0:
                st.error("❌ Stok habis")
                st.button("Stok Habis", disabled=True, use_container_width=True, key=nama)
            elif stok <= 5:
                st.warning(f"⚠️ Sisa {stok}, buruan!")
                pesan = urllib.parse.quote(f"Halo Toko Tyo, saya mau pesan {nama} ({harga_teks}). Masih ada?")
                st.link_button("💬 Pesan via WhatsApp", f"https://wa.me/{NOMOR_WA}?text={pesan}", use_container_width=True)
            else:
                st.success(f"✅ Stok: {stok}")
                pesan = urllib.parse.quote(f"Halo Toko Tyo, saya mau pesan {nama} ({harga_teks}). Masih ada?")
                st.link_button("💬 Pesan via WhatsApp", f"https://wa.me/{NOMOR_WA}?text={pesan}", use_container_width=True)

st.divider()
st.caption("🛒 Toko Tyo - Jl. Raya Babelan, Bekasi | Buka 07.00 - 21.00 WIB | Harga dapat berubah sewaktu-waktu")
