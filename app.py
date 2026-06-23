import streamlit as st
from google import genai
from google.genai import types
from PIL import Image

# Setup paparan Streamlit
st.set_page_config(page_title="Quick Chart Analyst", layout="centered")
st.title("📊 Analisis Chart Ekspres")
st.write("Muat naik gambar chart untuk dapatkan analisis ringkas.")

# Input API Key (Boleh juga diset sebagai environment variable)
api_key = st.sidebar.text_input("Masukkan Gemini API Key:", type="password")

# Ruang muat naik gambar
uploaded_file = st.file_uploader("Pilih gambar chart (PNG/JPG)...", type=["png", "jpg", "jpeg"])

if uploaded_file and api_key:
    # Paparkan gambar yang dimuat naik
    image = Image.open(uploaded_file)
    st.image(image, caption="Chart yang dimuat naik", use_container_width=True)
    
    if st.button("Mula Analisis 🚀"):
        with st.spinner("Sedang membaca chart..."):
            try:
                # Initialize Google GenAI Client
                client = genai.Client(api_key=api_key)
                
                # Prompt yang dioptimumkan untuk hasil yang ringkas & padat
                prompt = """
                Analyze this trading chart with precision. Provide a concise, brief summary.
                
                Format response:
                - Trend: [Bullish/Bearish/Sideways + brief strength]
                - Key Support: [Price level]
                - Key Resistance: [Price level]
                - Signal: [Buy/Sell/Hold based on immediate price action]
                - Entry: [Price]
                - Stop Loss: [Price]
                - Take Profit: [Price]
                
                Be brief. Keep reasons to maximum 1 short sentence per line.
                """
                
                # Panggil model Gemini 2.5 Flash (Sangat laju dan jimat token)
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=[image, prompt]
                )
                
                # Paparkan hasil analisis
                st.success("Analisis Selesai!")
                st.markdown("---")
                st.markdown(response.text)
                st.markdown("---")
                
            except Exception as e:
                st.error(f"Ralat: {e}")

elif not api_key:
    st.info("Sila masukkan Gemini API Key di bahagian menu tepi (sidebar) untuk bermula.")