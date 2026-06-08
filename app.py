import streamlit as st
from FSM import EcoFSM

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="🌍 EcoHero Challenge Bot",
    page_icon="🌱",
    layout="wide"
)

# =====================================
# CSS
# =====================================
st.markdown("""
<style>

.main {
    background-color: #f5fff5;
}

.stMetric {
    background-color: white;
    padding: 10px;
    border-radius: 10px;
    border: 1px solid #d6eadf;
}

.feature-box {
    padding: 15px;
    border-radius: 12px;
    background-color: grey;
    border: 1px solid #d6eadf;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SESSION STATE
# =====================================
if "bot" not in st.session_state:

    st.session_state.bot = EcoFSM()

    st.session_state.history = [
        {
            "role": "assistant",
            "content": st.session_state.bot.get_response()
        }
    ]

bot = st.session_state.bot

# =====================================
# DATA USER
# =====================================
score = bot.score
badge = bot.engine.get_badge(score)
level = bot.engine.get_level(score)
progress = bot.engine.get_progress(score)

# =====================================
# HEADER
# =====================================
st.title("🌍 EcoHero Challenge Bot")

st.caption(
    "Chatbot Edukasi Lingkungan Berbasis FSM"
)

st.divider()

# =====================================
# METRIC
# =====================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🏆 Skor", score)

with col2:
    st.metric("⭐ Level", level)

with col3:
    st.metric("🎖️ Badge", badge)

with col4:
    st.metric(
        "📈 Progress",
        f"{int(progress * 100)}%"
    )

st.progress(progress)

st.divider()

# =====================================
# TABS
# =====================================
tab1, tab2, tab3 = st.tabs(
    [
        "💬 EcoBot",
        "🌍 Fitur",
        "📖 Panduan"
    ]
)

# =====================================
# TAB CHAT
# =====================================
with tab1:

    col_chat, col_info = st.columns([3, 1])

    # ===============================
    # CHAT AREA
    # ===============================
    with col_chat:

        chat_container = st.container(height=500)

        with chat_container:

            for msg in st.session_state.history:

                with st.chat_message(
                    msg["role"]
                ):
                    st.markdown(
                        msg["content"]
                    )

        prompt = st.chat_input(
            "Ketik challenge, kuis, aksi, simulasi, karbon, tips..."
        )

        if prompt:

            st.session_state.history.append(
                {
                    "role": "user",
                    "content": prompt
                }
            )

            bot.step(prompt)

            st.session_state.history.append(
                {
                    "role": "assistant",
                    "content": bot.get_response()
                }
            )

            st.rerun()

    # ===============================
    # INFO PANEL
    # ===============================
    with col_info:

        st.subheader("📌 Status")

        st.info(
            f"State Saat Ini:\n\n{bot.state.name}"
        )

        st.markdown("---")

        st.subheader("👤 Profil")

        st.write(
            f"🏆 Skor : {score}"
        )

        st.write(
            f"⭐ Level : {level}"
        )

        st.write(
            f"🎖️ Badge : {badge}"
        )

        st.markdown("---")

        if st.button(
            "🔄 Reset Bot"
        ):

            st.session_state.bot = EcoFSM()

            st.session_state.history = [
                {
                    "role": "assistant",
                    "content":
                    st.session_state.bot.get_response()
                }
            ]

            st.rerun()

# =====================================
# TAB FITUR
# =====================================
with tab2:

    st.header(
        "🌍 Fitur EcoHero Bot"
    )

    st.markdown("""
### 🌱 Daily Eco Challenge
Menjawab tantangan harian ramah lingkungan.

### ❓ Kuis Lingkungan
Menguji pengetahuan tentang lingkungan.

### 🌳 Eco Action Tracker
Mencatat aktivitas ramah lingkungan.

### 🎯 Misi Harian
Menampilkan target kegiatan ramah lingkungan.

### 🌍 Eco Simulator
Simulasi pengambilan keputusan yang berdampak pada lingkungan.

### 🌫️ Kalkulator Jejak Karbon
Menghitung estimasi emisi CO₂ berdasarkan kendaraan dan jarak tempuh.

### 💡 Eco Tips Assistant
Memberikan tips menjaga lingkungan.

### 🏆 Skor & Badge
Mengumpulkan poin dan meningkatkan level pengguna.
""")

# =====================================
# TAB PANDUAN
# =====================================
with tab3:

    st.header(
        "📖 Cara Menggunakan"
    )

    st.markdown("""
### 🌱 Challenge

Ketik:

challenge

Lalu jawab:

ya / tidak

---

### ❓ Kuis

Ketik:

kuis

Lalu jawab:

a atau b

---

### 🌳 Action Tracker

Ketik:

aksi

Pilih:

1 = Menanam Pohon

2 = Membawa Tumbler

3 = Naik Sepeda

4 = Daur Ulang Sampah

---

### 🎯 Misi

Ketik:

misi

---

### 🌍 Simulator

Ketik:

simulasi

Pilih jawaban yang tersedia.

---

### 🌫️ Kalkulator Karbon

Ketik:

karbon

Pilih kendaraan:

motor
mobil
bus
kereta
sepeda

Masukkan jarak tempuh (km).

---

### 💡 Tips Lingkungan

Ketik:

tips

Pilih topik:

menghemat listrik
mencegah banjir
mengurangi sampah plastik
hemat air

---

### 🏆 Skor

Ketik:

skor
""")