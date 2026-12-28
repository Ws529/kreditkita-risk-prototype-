import streamlit as st

from predict import nilai_pengajuan

st.title("Prototipe Skoring Risiko Pinjaman - KreditKita")

usia = st.number_input("Usia", 21, 65, 30)
pendapatan = st.number_input(
    "Pendapatan bulanan (Rp)", 1_000_000, 100_000_000, 6_000_000, step=500_000
)
pinjaman = st.number_input(
    "Jumlah pinjaman (Rp)", 1_000_000, 100_000_000, 25_000_000, step=1_000_000
)
tenor = st.selectbox("Tenor (bulan)", [3, 6, 12, 24], index=1)
telat = st.number_input("Riwayat telat bayar (kali)", 0, 20, 0)
kerja = st.selectbox("Pekerjaan", ["karyawan", "wiraswasta", "freelance", "lainnya"])
tier = st.selectbox("Tier kota", [1, 2, 3], index=1)
rumah = st.checkbox("Punya rumah")

if st.button("Hitung risiko"):
    data = {
        "usia": usia,
        "pendapatan_bulanan": pendapatan,
        "jumlah_pinjaman": pinjaman,
        "tenor_bulan": tenor,
        "riwayat_telat": telat,
        "pekerjaan": kerja,
        "kota_tier": tier,
        "punya_rumah": int(rumah),
        "rasio_cicilan": round(pinjaman / tenor / pendapatan, 3),
    }
    try:
        hasil = nilai_pengajuan(data)
    except ValueError as err:
        st.error(f"Input tidak valid: {err}")
    else:
        st.metric("Probabilitas gagal bayar", f"{hasil['probabilitas_gagal_bayar']:.1%}")
        if hasil["keputusan"] == "TOLAK/REVIEW":
            st.error("Rekomendasi: TOLAK / kirim ke review manual")
        else:
            st.success("Rekomendasi: SETUJUI")
        st.write("Alasan utama (kontribusi fitur):")
        for item in hasil["alasan_utama"]:
            st.write(f"- `{item['fitur']}`: {item['kontribusi']:+.3f}")
        st.caption("Prototipe untuk uji coba; keputusan akhir oleh analis kredit.")
