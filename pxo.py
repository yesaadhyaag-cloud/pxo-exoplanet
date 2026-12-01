import streamlit as st
import math, wave, struct, io
import matplotlib.pyplot as plt

st.set_page_config(page_title="30 Famous Exoplanets", layout="wide")

EXO = (
    ("Proxima Cen b", 1.07, -39, 11.2, "Rocky HZ", 1), ("TRAPPIST-1e", 0.92, -22, 6.1, "Rocky HZ", 1),
    ("TRAPPIST-1d", 0.78, 15, 4.0, "Rocky HZ", 1), ("TRAPPIST-1f", 1.04, -54, 9.2, "Ice/Ocean HZ", 1),
    ("Kepler-452b", 1.63, -8, 384.8, "Super-Earth HZ", 1), ("Kepler-186f", 1.17, -85, 129.9, "Rocky HZ", 1),
    ("Kepler-22b", 2.38, 22, 289.9, "Ocean World HZ", 1), ("Kepler-442b", 1.34, -40, 112.3, "Super-Earth HZ", 1),
    ("Kepler-62f", 1.41, -65, 267.3, "Super-Earth HZ", 1), ("TOI-700 d", 1.19, -4, 37.4, "Rocky HZ", 1),
    ("LHS 1140 b", 1.73, -47, 24.7, "Ocean Super-Earth", 1), ("K2-18b", 2.61, -8, 32.9, "Hycean World", 1),
    ("Teegarden b", 1.02, 28, 4.9, "Rocky HZ", 1), ("Wolf 1061c", 1.66, -50, 17.9, "Super-Earth HZ", 1),
    ("Gliese 667Cc", 1.54, 4, 28.1, "Super-Earth HZ", 1), ("51 Pegasi b", 13.5, 1010, 4.2, "Hot Jupiter", 0),
    ("HD 209458 b", 15.1, 1180, 3.5, "Evaporating Giant", 0), ("HD 189733 b", 12.7, 920, 2.2, "Glass-Rain Giant", 0),
    ("WASP-12b", 21.3, 2250, 1.1, "Egg-Shaped Giant", 0), ("WASP-76b", 20.5, 2400, 1.8, "Iron-Rain Giant", 0),
    ("KELT-9b", 21.2, 4300, 1.5, "Ultra-Hot Giant", 0), ("55 Cancri e", 1.87, 1700, 0.7, "Diamond Lava World", 0),
    ("CoRoT-7b", 1.58, 1800, 0.85, "Lava Super-Earth", 0), ("Kepler-10b", 1.47, 1560, 0.84, "Scorched Rocky", 0),
    ("Kepler-16b", 8.45, -70, 228.8, "Tatooine 2-Sun", 0), ("GJ 1214 b", 2.74, 230, 1.58, "Steam Waterworld", 0),
    ("PSR B1257+12b", 0.35, 120, 25.3, "Pulsar Zombie World", 0), ("HR 8799 e", 13.1, 880, 16400, "Young Gas Giant", 0),
    ("J1407b", 16.0, 600, 3725, "Super-Saturn Rings", 0), ("Gliese 436 b", 4.17, 439, 2.64, "Burning Ice Neptune", 0)
)

def make_wav(re, tc, hz):
    freq = max(65.0, min(620.0, 460.0 / math.sqrt(re) + max(-50, min(200, tc * 0.08))))
    rate, dur, buf = 22050, 2.0, bytearray()
    for i in range(int(rate * dur)):
        t = i / rate
        env = math.sin(math.pi * min(1.0, t / dur)) ** 1.3
        if hz:
            w = (math.sin(2*math.pi*freq*t) + 0.7*math.sin(2*math.pi*freq*1.25*t) + 0.5*math.sin(2*math.pi*freq*1.5*t)) / 2.2
        elif re < 4.5:
            dec = math.exp(-t * 1.3)
            w = dec * (math.sin(2*math.pi*freq*t) + 0.6*math.sin(2*math.pi*freq*2.0*t)) / 1.6
        else:
            w = (math.sin(2*math.pi*freq*t) + 0.8*math.sin(2*math.pi*freq*1.5*t) + 0.5*math.sin(2*math.pi*freq*0.5*t)) / 2.3
        buf += struct.pack("<h", max(-32767, min(32767, int(env * w * 25000))))
    bio = io.BytesIO()
    with wave.open(bio, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(rate); wf.writeframes(buf)
    return bio.getvalue(), freq

if "sel" not in st.session_state:
    st.session_state.sel = 0

st.title("30 FAMOUS EXOPLANETS — NASA SONIFICATION STUDIO")

col_left, col_right = st.columns([1.2, 1.5])

with col_right:
    st.subheader("Select an Exoplanet")
    cols = st.columns(3)
    for idx, (name, re, tc, per, ptype, hz) in enumerate(EXO):
        if cols[idx % 3].button(f"{idx+1}. {name}", key=f"btn_{idx}", use_container_width=True):
            st.session_state.sel = idx

name, re, tc, per, ptype, hz = EXO[st.session_state.sel]
wav_bytes, freq = make_wav(re, tc, hz)

with col_left:
    st.info(f"**{name}** | Type: {ptype} | Radius: {re}x Earth | Temp: {tc}°C | Orbit: {per}d | Tone: {freq:.0f} Hz")
    st.audio(wav_bytes, format="audio/wav", autoplay=True)

    fig, ax = plt.subplots(figsize=(5, 5), facecolor="#03040a")
    ax.set_facecolor("#03040a")
    ax.set_xlim(-170, 170); ax.set_ylim(-170, 170); ax.axis("off")

    if hz:
        ax.add_patch(plt.Circle((0, 0), 125, color="#064e3b", alpha=0.5))
        ax.add_patch(plt.Circle((0, 0), 75, color="#03040a"))
    orb_r = 100 if hz else (45 if tc > 500 else 145)
    ax.add_patch(plt.Circle((0, 0), orb_r, fill=False, edgecolor="#64748b", linestyle="--"))
    ax.add_patch(plt.Circle((0, 0), 14, color="#facc15"))

    pcol = "#4ade80" if hz else ("#38bdf8" if re < 4 else "#f43f5e")
    pr = max(5, min(18, 4 + re * 1.1))
    ax.add_patch(plt.Circle((orb_r * math.cos(0.8), orb_r * math.sin(0.8)), pr, color=pcol))
    ax.set_title(f"ORBIT: {name.upper()}", color="#38bdf8", fontsize=11, fontweight="bold")
    st.pyplot(fig)
