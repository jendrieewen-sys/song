import streamlit as st
import requests
import random

st.set_page_config(page_title="Tebak Lagu Suara Asli", page_icon="🎧", layout="centered")

st.markdown("""
<style>
div.stButton > button {
    height: 54px !important;
    font-size: 16px !important;
    font-weight: bold !important;
    border-radius: 10px !important;
    margin-bottom: 6px !important;
}
.audio-panel {
    background-color: #1e2530;
    border: 2px solid #ec4899;
    border-radius: 14px;
    padding: 16px;
    text-align: center;
    margin: 12px 0;
}
</style>
""", unsafe_allow_html=True)

# Daftar Lagu Populer (Judul Lagu, Nama Penyanyi)
DAFTAR_LAGU = [
    ("Hati-Hati di Jalan", "Tulus"),
    ("Sial", "Mahalini"),
    ("Komang", "Raim Laode"),
    ("Monokrom", "Tulus"),
    ("Melukis Senja", "Budi Doremi"),
    ("Tak Ingin Usai", "Keisya Levronka"),
    ("Akad", "Payung Teduh"),
    ("Laskar Pelangi", "Nidji"),
    ("Kangen", "Dewa 19"),
    ("Separuh Aku", "Noah"),
    ("Dan", "Sheila On 7"),
    ("Sephia", "Sheila On 7"),
    ("Evaluasi", "Hindia"),
    ("Rumah ke Rumah", "Hindia"),
    ("Bertaut", "Nadin Amizah"),
    ("Sempurna", "Andra and The Backbone"),
    ("Shape of You", "Ed Sheeran"),
    ("Perfect", "Ed Sheeran"),
    ("Someone You Loved", "Lewis Capaldi"),
    ("Blinding Lights", "The Weeknd"),
    ("As It Was", "Harry Styles"),
    ("Bohemian Rhapsody", "Queen"),
    ("Welcome to the Black Parade", "My Chemical Romance"),
    ("Helena", "My Chemical Romance")
]

@st.cache_data(ttl=3600)
def ambil_audio_lagu(judul, penyanyi):
    """Mengambil link preview audio MP3 30 detik dari iTunes API"""
    query = f"{judul} {penyanyi}"
    url = "https://apple.com"
    params = {"term": query, "media": "music", "entity": "song", "limit": 3}
    try:
        res = requests.get(url, params=params, timeout=8)
        data = res.json()
        for track in data.get("results", []):
            preview_url = track.get("previewUrl")
            if preview_url:
                return preview_url
    except Exception:
        pass
    return None

def buat_soal_baru():
    # Cari lagu yang memiliki link suara aktif
    kandidat = random.sample(DAFTAR_LAGU, len(DAFTAR_LAGU))
    lagu_terpilih = None
    audio_url = None

    for judul, penyanyi in kandidat:
        link = ambil_audio_lagu(judul, penyanyi)
        if link:
            lagu_terpilih = (judul, penyanyi)
            audio_url = link
            break

    if not lagu_terpilih:
        st.error("Gagal memuat suara lagu. Periksa koneksi internet Anda lalu muat ulang halaman.")
        st.stop()

    judul_benar, penyanyi_benar = lagu_terpilih
    label_benar = f"{judul_benar} - {penyanyi_benar}"

    # Ambil 3 pengecoh acak
    semua_lain = [f"{j} - {p}" for j, p in DAFTAR_LAGU if j != judul_benar]
    pengecoh = random.sample(semua_lain, 3)

    opsi = pengecoh + [label_benar]
    random.shuffle(opsi)

    st.session_state.label_benar = label_benar
    st.session_state.audio_url = audio_url
    st.session_state.opsi = opsi
    st.session_state.sudah_jawab = False
    st.session_state.hasil = ""

if "skor" not in st.session_state:
    st.session_state.skor = 0
if "nyawa" not in st.session_state:
    st.session_state.nyawa = 5
if "label_benar" not in st.session_state:
    with st.spinner("Menyiapkan audio lagu..."):
        buat_soal_baru()

st.markdown("<h2 style='text-align:center; margin-bottom:5px;'>🎧 Tebak Lagu</h2>", unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])
with col1:
    nyawa_ikon = "❤️" * st.session_state.nyawa + "🖤" * (5 - st.session_state.nyawa)
    st.markdown(f"**Nyawa:** {nyawa_ikon}")
with col2:
    st.metric("Skor", f"{st.session_state.skor} Poin")

if st.session_state.nyawa <= 0:
    st.error(f"💀 **GAME OVER!** Skor Akhir Anda: **{st.session_state.skor} Poin**")
    if st.button("🔄 Main Lagi dari Awal", use_container_width=True):
        st.session_state.skor = 0
        st.session_state.nyawa = 5
        buat_soal_baru()
        st.rerun()
    st.stop()

# Pemutar Audio Suara Asli (Tanpa Clue Teks)
st.markdown("<div class='audio-panel'>🔊 <b>Putar suara di bawah dan tebak judul lagunya!</b></div>", unsafe_allow_html=True)
st.audio(st.session_state.audio_url, format="audio/mp4")

# 4 Pilihan Jawaban (A, B, C, D)
huruf = ["A", "B", "C", "D"]
for idx, pilihan in enumerate(st.session_state.opsi):
    if st.button(
        f"{huruf[idx]}.  {pilihan}",
        key=f"btn_{idx}_{st.session_state.label_benar}",
        disabled=st.session_state.sudah_jawab,
        use_container_width=True
    ):
        st.session_state.sudah_jawab = True
        if pilihan == st.session_state.label_benar:
            st.session_state.skor += 10
            st.session_state.hasil = "benar"
        else:
            st.session_state.nyawa -= 1
            st.session_state.hasil = "salah"
        st.rerun()

if st.session_state.sudah_jawab:
    if st.session_state.hasil == "benar":
        st.success(f"🎉 **TEPAT!** Lagu ini adalah **{st.session_state.label_benar}** (+10 Poin)")
    else:
        st.error(f"❌ **SALAH!** Jawaban yang benar adalah **{st.session_state.label_benar}**")

    if st.button("➡️ Lagu Berikutnya", use_container_width=True):
        with st.spinner("Memuat lagu berikutnya..."):
            buat_soal_baru()
        st.rerun()
