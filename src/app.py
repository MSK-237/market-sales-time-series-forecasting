import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

st.title("Market Ürün Satış Tahmini")

st.write(
    "Bu uygulama, geçmiş günlük satış verilerine göre gelecek dönem satış tahmini yapar. "
    "Model olarak haftalık mevsimselliği dikkate alan SARIMA modeli kullanılmıştır."
)

with open("sarima_model.pkl", "rb") as file:
    model = pickle.load(file)

st.success("Model başarıyla yüklendi.")

gun_sayisi = st.slider(
    "Kaç günlük tahmin yapmak istiyorsunuz?",
    min_value=7,
    max_value=60,
    value=30
)

forecast = model.forecast(steps=gun_sayisi)

forecast_df = pd.DataFrame({
    "Gün": range(1, gun_sayisi + 1),
    "Tahmini Satış": forecast.values
})

st.subheader("Tahmin Tablosu")
st.dataframe(forecast_df)

st.subheader("Tahmin Grafiği")

plt.figure(figsize=(10,5))
plt.plot(forecast_df["Gün"], forecast_df["Tahmini Satış"], marker="o")
plt.title("Gelecek Günler İçin Satış Tahmini")
plt.xlabel("Gün")
plt.ylabel("Tahmini Satış")
plt.grid(True)

st.pyplot(plt)