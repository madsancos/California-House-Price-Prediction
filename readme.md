# Kaliforniya Konut Fiyat Tahmincisi (California House Price Prediction)

Bu proje, 1990 yılı Kaliforniya Nüfus Sayımı verilerini kullanarak, konut bloklarının bölgesel özelliklerine göre medyan konut fiyatlarını tahmin eden bir makine öğrenmesi uygulamasıdır.

## 🚀 Proje Hakkında
Bu çalışma, veri ön işleme, öznitelik mühendisliği (feature engineering) ve en iyi regresyon modelinin seçilmesi süreçlerini kapsayan uçtan uca bir veri bilimi projesidir. Projede **XGBoost** algoritması ile en yüksek doğruluk oranına ulaşılmıştır.

## 🛠 Kullanılan Teknolojiler
* **Python 3.x**
* **Pandas & NumPy** (Veri manipülasyonu)
* **Scikit-learn** (Pipeline ve model değerlendirme)
* **XGBoost** (Nihai tahmin modeli)
* **Streamlit** (Web arayüzü)
* **Joblib** (Model serileştirme)

## 📂 Proje Yapısı
* `clean_model.joblib`: Eğitilmiş XGBoost model dosyası.
* `ap.py`: Kullanıcı dostu Streamlit web arayüzü kodları.
* `Notebooks/`: Veri analizi ve model eğitim süreçlerini içeren Jupyter Notebook dosyaları.

## ⚙️ Nasıl Çalıştırılır?

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install streamlit pandas joblib xgboost scikit-learn