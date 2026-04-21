import streamlit as st
import pandas as pd
import joblib

# Saf XGBoost modelini yükle (Pipeline/Transformer bağımlılığı yok)
model = joblib.load('clean_model.joblib')

st.title("🏠 Kaliforniya Konut Fiyat Tahmincisi")

with st.form("tahmin_formu"):
    c1, c2 = st.columns(2)
    with c1:
        longitude = st.number_input("Boylam", value=-122.23, step=0.01)
        latitude = st.number_input("Enlem", value=37.88, step=0.01)
        housing_median_age = st.number_input("Bina Yaşı", value=41.0, step=1.0)
        total_rooms = st.number_input("Toplam Oda", value=880.0, step=1.0)
        total_bedrooms = st.number_input("Toplam Yatak Odası", value=129.0, step=1.0)
    with c2:
        population = st.number_input("Nüfus", value=322.0, step=1.0)
        households = st.number_input("Hane Sayısı", value=126.0, step=1.0)
        median_income = st.number_input("Medyan Gelir", value=8.3252, step=0.0001)
        ocean_proximity = st.selectbox("Denize Yakınlık", ['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN'], index=3)
    
    submit = st.form_submit_button("Tahmin Et")

if submit:
    # Ham veriyi DataFrame'e çevir
    df = pd.DataFrame({
        'longitude': [longitude], 'latitude': [latitude], 'housing_median_age': [housing_median_age],
        'total_rooms': [total_rooms], 'total_bedrooms': [total_bedrooms], 'population': [population],
        'households': [households], 'median_income': [median_income]
    })
    
    # Feature Engineering (Eğitimdeki formüllerin aynısı)
    df['rooms_per_household'] = df['total_rooms'] / df['households']
    df['bedrooms_per_room'] = df['total_bedrooms'] / df['total_rooms']
    df['population_per_household'] = df['population'] / df['households']
    df['income_per_person'] = df['median_income'] / (df['population'] / df['households'])
    
    #  Kategori Kodlama (One-Hot Encoding Manuel)
    for cat in ['INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN']:
        df[f'ocean_proximity_{cat}'] = 1 if ocean_proximity == cat else 0
    
    # Sütun Sıralaması (Eğitimdeki X_train ile aynı olmalı)
    expected_cols = [
        'longitude', 'latitude', 'housing_median_age', 'total_rooms', 'total_bedrooms', 
        'population', 'households', 'median_income', 'rooms_per_household', 
        'bedrooms_per_room', 'population_per_household', 'income_per_person',
        'ocean_proximity_INLAND', 'ocean_proximity_ISLAND', 
        'ocean_proximity_NEAR BAY', 'ocean_proximity_NEAR OCEAN'
    ]
    
    # Sıralamayı uygula
    df = df[expected_cols]
    
    # Tahmin
    prediction = model.predict(df)
    
    st.success(f"### Tahmini Konut Fiyatı: ${prediction[0]:,.2f}")


#  İmza 
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center;">
        <p><b>Geliştirici:</b> Serdar ÖNAL | İnşaat Mühendisi & Yapay Zeka Geliştiricisi | 2026</p>
    </div>
    """, unsafe_allow_html=True
)