
# === KODE app.py VERSION FIX ===
import streamlit as st
import pandas as pd
import pickle

with open('best_model.pkl','rb') as f:
    model = pickle.load(f)

with open('model_columns.pkl','rb') as f:
    training_columns = pickle.load(f)

# ==================================
# PAGE CONFIG
# ==================================
st.set_page_config(
    page_title="Prediksi Harga Rumah - Baby Blue PRO Edition",
    layout="wide"
)

# ==================================
# BABY BLUE PRO CSS (ANIMATED)
# ==================================
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;800;900&display=swap');

html, body, .stApp {
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(135deg, #dff1ff 0%, #c7e7ff 35%, #b7e1ff 65%, #a3d8ff 100%);
    background-size: 400% 400%;
    animation: bgMove 18s ease infinite;
}

@keyframes bgMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.main-title {
    font-size: 48px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg, #1a6fff, #4ab4ff, #9be4ff, #4ab4ff, #1a6fff);
    background-size: 300%;
    -webkit-background-clip: text;
    color: transparent;
    animation: shine 6s infinite linear;
}

@keyframes shine {
    0% { background-position: 0%; }
    100% { background-position: 300%; }
}

.sub-title {
    font-size: 20px;
    text-align: center;
    opacity: 0.8;
    margin-bottom: 25px;
}

.glass-card {
    background: rgba(255, 255, 255, 0.55);
    backdrop-filter: blur(18px);
    border-radius: 18px;
    padding: 25px;
    animation: fadeInUp 1.3s ease;
}

.pred-card {
    padding: 35px;
    border-radius: 22px;
    background: linear-gradient(135deg, #0099ff, #33bbff);
    color: white;
    font-size: 32px;
    font-weight: 900;
    text-align: center;
    animation: float 4s ease-in-out infinite;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# HEADER
# ==================================
st.markdown('<div class="main-title">🏠 Prediksi Harga Rumah</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Gradient Boosting Model • Baby Blue UI</div>', unsafe_allow_html=True)

# ==================================
# NEIGHBORHOOD LIST
# ==================================
neigh_map = {
    'NAmes': 'North Ames','CollgCr': 'College Creek','OldTown': 'Old Town',
    'Edwards': 'Edwards','Somerst': 'Somerset','Gilbert': 'Gilbert',
    'NridgHt': 'Northridge Heights','Sawyer': 'Sawyer','NWAmes': 'Northwest Ames',
    'SawyerW': 'Sawyer West','BrkSide': 'Brookside','Mitchel': 'Mitchell',
    'Crawfor': 'Crawford','IDOTRR': 'Iowa DOT & Rel','Timber': 'Timberland',
    'NoRidge': 'Northridge','StoneBr': 'Stone Brook','SWISU': 'SW of ISU',
    'ClearCr': 'Clear Creek','MeadowV': 'Meadow Village','Blmngtn': 'Bloomington Heights',
    'BrDale': 'Briardale','NPkVill': 'Northpark Villa','Veenker': 'Veenker',
    'Blueste': 'Bluestem','Greens': 'Greens','GrnHill': 'Green Hill','Landmrk': 'Landmark'
}

neigh_keys = list(neigh_map.keys())

# ==================================
# INPUT BOXES
# ==================================
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
st.subheader("⚙️ Parameter Rumah")

col1, col2, col3 = st.columns(3)

with col1:
    overall_qual = st.number_input("🏅 Kualitas Rumah", 1, 10, 5)
    garage_cars = st.number_input("🚗 Kapasitas Garasi", 0, 4, 1)
    full_bath = st.number_input("🛁 Jumlah Kamar Mandi", 0, 4, 1)

with col2:
    gr_liv_area = st.number_input("📏 Luas Area Tinggal", 300, 4000, 1500)
    garage_area = st.number_input("📐 Luas Garasi (SF)", 0, 1200, 300)
    tot_rooms = st.number_input("🚪 Total Ruangan", 2, 18, 6)

with col3:
    total_bsmt_sf = st.number_input("⬇️ Total Basement (SF)", 0, 3000, 800)
    first_flr_sf = st.number_input("🏠 Luas Lantai 1 (SF)", 200, 3000, 1000)
    month_name = st.selectbox("📅 Bulan Penjualan",
        ['January','February','March','April','May','June',
         'July','August','September','October','November','December'])

neighborhood = st.selectbox("📍 Lingkungan Perumahan", neigh_keys, format_func=lambda x: neigh_map[x])

st.markdown("</div>", unsafe_allow_html=True)

# ==================================
# PREP INPUT → MATCH TRAINING COLUMNS
# ==================================
df_input = pd.DataFrame({
    'Overall Qual': [overall_qual],
    'Gr Liv Area': [gr_liv_area],
    'Garage Cars': [garage_cars],
    'Garage Area': [garage_area],
    'Total Bsmt SF': [total_bsmt_sf],
    '1st Flr SF': [first_flr_sf],
    'Full Bath': [full_bath],
    'TotRms AbvGrd': [tot_rooms],
    'month_name': [month_name],
    'Neighborhood': [neighborhood]
})

# Buat frame final
final_input = pd.DataFrame(columns=training_columns)
final_input.loc[0] = 0

# Isi fitur numerik
for col in ['Overall Qual','Gr Liv Area','Garage Cars','Garage Area',
            'Total Bsmt SF','1st Flr SF','Full Bath','TotRms AbvGrd']:
    final_input.loc[0, col] = df_input[col][0]

# One-Hot Encoding match training
for col in training_columns:
    if col.startswith("month_name_"):
        final_input.loc[0, col] = int(col == f"month_name_{df_input['month_name'][0]}")
    if col.startswith("Neighborhood_"):
        final_input.loc[0, col] = int(col == f"Neighborhood_{df_input['Neighborhood'][0]}")

# ==================================
# PREDICTION
# ==================================
st.header("🔮 Hasil Prediksi")

if st.button("✨ Hitung Prediksi Harga"):
    pred = model.predict(final_input)[0]
    st.markdown(
        f"<div class='pred-card'>Harga Rumah Diprediksi:<br><b>${pred:,.2f}</b></div>",
        unsafe_allow_html=True
    )
