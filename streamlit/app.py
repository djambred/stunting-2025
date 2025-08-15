import streamlit as st

# =========================================================================
# KELOMPOK 1: LOGIKA PERHITUNGAN
# Bagian ini berisi semua fungsi Python untuk menghitung kebutuhan gizi.
# =========================================================================

def hitung_imt(berat, tinggi):
    """Menghitung Indeks Massa Tubuh (IMT)"""
    tinggi_meter = tinggi / 100
    imt = berat / (tinggi_meter ** 2)
    return imt

def hitung_bmr(berat, tinggi, usia, jenis_kelamin):
    """Menghitung Basal Metabolic Rate (BMR) dengan rumus Mifflin-St Jeor"""
    if jenis_kelamin == "Laki-laki":
        bmr = (10 * berat) + (6.25 * tinggi) - (5 * usia) + 5
    else:  # Perempuan
        bmr = (10 * berat) + (6.25 * tinggi) - (5 * usia) - 161
    return bmr

def hitung_kalori_harian(bmr, aktivitas_factor):
    """Menghitung Total Kebutuhan Kalori Harian"""
    return bmr * aktivitas_factor

def hitung_makronutrien(kalori):
    """Membagi kalori ke dalam makronutrien (persentase umum)"""
    protein_gram = (kalori * 0.20) / 4
    lemak_gram = (kalori * 0.30) / 9
    karbo_gram = (kalori * 0.50) / 4
    return protein_gram, lemak_gram, karbo_gram

# =========================================================================
# KELOMPOK 2: ANTARMUKA APLIKASI (UI) dan LOGIKA UTAMA
# =========================================================================

st.set_page_config(page_title="Stunting Gizi", page_icon="🍏", layout="wide")
st.title("🍏 Stunting Gizi & Rekomendasi")
st.info("⚠️ **Disclaimer:** Aplikasi ini hanya memberikan estimasi dan bukan pengganti konsultasi dengan ahli gizi profesional.")
st.markdown("Isi data diri Anda untuk mendapatkan estimasi kebutuhan nutrisi harian dan saran yang dipersonalisasi.")

# Membuat tiga kolom untuk tata letak
kolom_kiri, kolom_tengah, kolom_kanan = st.columns([1, 1, 1])

# Input data di kolom kiri
with kolom_kiri:
    st.header("1. Masukkan Data Diri Anda")
    jenis_kelamin = st.radio("Jenis Kelamin", ["Perempuan", "Laki-laki"])
    usia = st.number_input("Usia (tahun)", min_value=1, max_value=120, value=25)
    tinggi = st.number_input("Tinggi Badan (cm)", min_value=50, max_value=250, value=165)
    berat = st.number_input("Berat Badan (kg)", min_value=1, max_value=300, value=60)
    
    tingkat_aktivitas = st.selectbox(
        "Tingkat Aktivitas Fisik",
        ["Sangat Ringan", "Ringan", "Sedang", "Berat"]
    )
    
    aktivitas_dict = {
        "Sangat Ringan": 1.2,
        "Ringan": 1.375,
        "Sedang": 1.55,
        "Berat": 1.725
    }
    aktivitas_factor = aktivitas_dict[tingkat_aktivitas]
    
    if st.button("Hitung Kebutuhan Gizi"):
        # Logika perhitungan dipicu setelah tombol diklik
        imt = hitung_imt(berat, tinggi)
        bmr = hitung_bmr(berat, tinggi, usia, jenis_kelamin)
        kalori = hitung_kalori_harian(bmr, aktivitas_factor)
        protein, lemak, karbo = hitung_makronutrien(kalori)
        
        # --- MENAMPILKAN HASIL ---
        with kolom_tengah:
            st.header("2. Hasil Analisis Gizi Anda")
            st.markdown("---")
            
            st.metric("Indeks Massa Tubuh (IMT)", f"{imt:.2f}")
            st.metric("Kebutuhan Kalori Harian", f"{kalori:.0f} Kkal")
        
        # --- MENAMPILKAN REKOMENDASI ---
        with kolom_kanan:
            st.header("3. Rekomendasi Gizi")
            st.markdown("---")
            
            # Rekomendasi berdasarkan IMT
            if imt < 18.5:
                st.warning("⚠️ **Status Gizi: Kurang Berat Badan**")
                st.markdown(f"Untuk mencapai berat badan ideal, Anda membutuhkan surplus kalori. Targetkan asupan sekitar **{kalori + 300:.0f} Kkal** per hari.")
            elif imt >= 18.5 and imt <= 24.9:
                st.success("✅ **Status Gizi: Normal**")
                st.markdown(f"Kondisi berat badan Anda ideal! Pertahankan pola makan seimbang dengan asupan sekitar **{kalori:.0f} Kkal** per hari.")
            else:
                st.error("❗ **Status Gizi: Kelebihan Berat Badan**")
                st.markdown(f"Untuk mencapai berat badan ideal, Anda perlu defisit kalori. Targetkan asupan sekitar **{kalori - 500:.0f} Kkal** per hari.")
            
            st.subheader("Rekomendasi Makronutrien")
            st.info(f"**Protein:** `{protein:.0f} gram`\n\n**Karbohidrat:** `{karbo:.0f} gram`\n\n**Lemak:** `{lemak:.0f} gram`")
            
            if jenis_kelamin == "Perempuan" and usia >= 18 and usia <= 40:
                st.subheader("Saran Tambahan untuk Calon Ibu")
                st.markdown("Penting untuk mengonsumsi **Asam Folat** setidaknya 400 mikrogram per hari.")

