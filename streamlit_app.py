import streamlit as st
import random

st.set_page_config(page_title="Game Penjumlahan Lucu", page_icon="🎉")

# --- CSS KAWAI UNTUK ANAK TK ---
st.markdown("""
    <style>
        .game-box {
            background: linear-gradient(135deg, #ffe7fa, #e5f1ff, #fff6e8);
            padding: 25px;
            border-radius: 20px;
            border: 4px dashed #ff9ae8;
            box-shadow: 0 0 18px rgba(255, 180, 230, 0.7);
        }
        .soal {
            font-size: 45px;
            text-align: center;
            color: #ff52c7;
            font-weight: bold;
        }
        .keren {
            font-size: 50px;
            text-align: center;
            color: #ff5edb;
            font-weight: bold;
            text-shadow: 3px 3px #ffd3f7;
            animation: pop 0.6s ease-in-out infinite alternate;
        }
        @keyframes pop {
            from { transform: scale(1); }
            to { transform: scale(1.15); }
        }
        .bing {
            text-align: center;
            font-size: 30px;
            color: #ff94ef;
        }
        .result-box {
            background: #c8ffd5;
            padding: 15px;
            text-align: center;
            border-radius: 15px;
            border: 3px solid #79ff7b;
            font-size: 25px;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)


# --- Judul ---
st.markdown("""
<h1 style='text-align:center; color:#ff44cc'>🎈🌈 Game Penjumlahan Anak TK 🌈🎈</h1>
<p style='text-align:center; color:#ff77d8; font-size:22px;'>
Ayo belajar sambil bermain! 💖✨
</p>
""", unsafe_allow_html=True)


# --- Generate Soal Baru jika belum ada ---
if "a" not in st.session_state:
    st.session_state.a = random.randint(0, 10)
    st.session_state.b = random.randint(0, 10)


# --- TAMPILKAN GAME ---
st.markdown("<div class='game-box'>", unsafe_allow_html=True)

st.markdown(
    f"<div class='soal'>{st.session_state.a}  +  {st.session_state.b}  =  ?</div>",
    unsafe_allow_html=True,
)

jawaban = st.number_input("Jawabanmu:", min_value=0, max_value=30, step=1)

cek_btn = st.button("🎀 Cek Jawaban 🎀")

st.markdown("</div>", unsafe_allow_html=True)


# --- LOGIKA JAWABAN ---
if cek_btn:
    hasil = st.session_state.a + st.session_state.b

    if jawaban == hasil:
        st.balloons()

        st.markdown("<p class='bing'>✨🌟✨🌟✨</p>", unsafe_allow_html=True)

        st.markdown("<p class='keren'>KAMU KEREN!!! 🎉🎉</p>", unsafe_allow_html=True)

        st.markdown(
            f"<div class='result-box'>Jawabanmu BENAR! 🎈✨</div>",
            unsafe_allow_html=True,
        )

        st.markdown("<p class='bing'>✨🌟✨🌟✨</p>", unsafe_allow_html=True)

        # Buat soal baru
        st.session_state.a = random.randint(0, 10)
        st.session_state.b = random.randint(0, 10)

    else:
        st.error("Yahh belum tepat! Coba lagi ya 😊❤️")



