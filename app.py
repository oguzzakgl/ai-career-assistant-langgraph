# careerAssistant/app.py
import os
import tempfile
from dotenv import load_dotenv
load_dotenv()

# API Key check
if "GEMINI_API_KEY" in os.environ and "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]

import streamlit as st
from careerAssistant.graph import kur_kariyer_grafigi

# Sayfa yapılandırması
st.set_page_config(
    page_title="AI Kariyer ve Basvuru Asistani",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Karanlık Tema ve Stil Dokunuşları
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: scale(1.02);
    }
    .score-card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #4CAF50;
        margin-bottom: 20px;
    }
    .missing-skill {
        background-color: #ef444422;
        color: #f87171;
        padding: 4px 10px;
        border-radius: 20px;
        margin: 4px;
        display: inline-block;
        border: 1px solid #ef444455;
    }
    </style>
""", unsafe_allow_html=True)

# Başlık
st.title("💼 AI Kariyer ve Basvuru Asistani")
st.markdown("CV'nizi ve basvurmak istediginiz is ilanini yukleyin; AI ajanlarimiz sizin icin uygunluk analizi yapsin, eksiklerinizi bulsun ve yol haritasi cikarsin.")

# Sol Sidebar (Girdiler)
with st.sidebar:
    st.header("📋 Girdi Alanlari")
    
    # CV Yükleme
    uploaded_file = st.file_uploader("CV Dosyanizi Yukleyin (PDF)", type=["pdf"])
    
    github_url = st.text_input(
        "GitHub Repository URL (Opsiyonel)", 
        placeholder="https://github.com/kullanici/repo-adi"
    )
    
    st.markdown("---")
    st.markdown("🔍 **MLOps Tracing**")
    st.markdown("[Phoenix Tracing Arayuzunu Ac](http://localhost:6006)")

# Ana Ekran
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Is Ilani Metni")
    is_ilani_metni = st.text_area(
        "Is ilaninin detaylarini buraya yapistirin:",
        height=350,
        placeholder="Aranan Nitelikler, Gorev Tanimi vb..."
    )

with col2:
    st.subheader("⚡ Analiz Durumu")
    
    if st.button("Kariyer Analizini Baslat 🚀"):
        if not uploaded_file:
            st.error("Lutfen analiz oncesi PDF formatinda bir CV yukleyin.")
        elif not is_ilani_metni.strip():
            st.error("Lutfen basvurmak istediginiz is ilani metnini girin.")
        else:
            with st.spinner("AI Ajanlarimiz CV ve Is Ilanini inceliyor..."):
                try:
                    # Yüklenen PDF'i geçici bir dosyaya kaydedelim
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        cv_yolu = tmp_file.name
                    
                    # Grafiği çalıştırıyoruz
                    app = kur_kariyer_grafigi()
                    sonuc = app.invoke({
                        "cv_yolu": cv_yolu,
                        "is_ilani": is_ilani_metni,
                        "github_repo_url": github_url,
                        "islem_loglari": []
                    })
                    
                    # Başarı durumu
                    st.success("Analiz basariyla tamamlandi!")
                    
                    # Sonuçları state'e kaydedip gösterelim
                    st.session_state["sonuc"] = sonuc
                    
                    # Geçici dosyayı temizleyelim
                    if os.path.exists(cv_yolu):
                        os.remove(cv_yolu)
                        
                except Exception as e:
                    st.error(f"Analiz sirasinda hata olustu: {e}")

# Sonuçların Listelenmesi
if "sonuc" in st.session_state:
    sonuc = st.session_state["sonuc"]
    
    st.markdown("---")
    st.header("🎯 Analiz Sonuclari")
    
    # Üst Kartlar (Skor ve Eksik Beceriler)
    res_col1, res_col2 = st.columns([1, 2])
    
    with res_col1:
        st.markdown(f"""
            <div class="score-card">
                <h3>UYGUNLUK SKORU</h3>
                <h1 style="color: #4CAF50; font-size: 4rem; margin: 0;">{sonuc.get('uygunluk_skoru')}/100</h1>
            </div>
        """, unsafe_allow_html=True)
        
    with res_col2:
        st.subheader("❌ Eksik Teknik Beceriler")
        eksikler = sonuc.get('eksik_beceriler', [])
        if eksikler:
            for beceri in eksikler:
                st.markdown(f'<span class="missing-skill">{beceri}</span>', unsafe_allow_html=True)
        else:
            st.success("Tebrikler! Is ilani ile %100 uyumlusunuz, eksik beceri bulunamadi.")

    st.markdown("---")
    
    # CV Önerileri ve Yol Haritası
    tab1, tab2, tab3 = st.tabs(["📝 CV Iyilestirme Onerileri", "🗺️ Kisisel Yol Haritasi", "⚙️ Islem Loglari"])
    
    with tab1:
        st.info("Ajanlarimizin CV'nizi ilana daha uygun hale getirmek icin sundugu spesifik oneriler:")
        st.markdown(sonuc.get('degisim_onerileri'))
        
    with tab2:
        st.markdown(sonuc.get('yol_haritasi'))
        
    with tab3:
        st.write("Ajanlarin arka planda calisma adimlari:")
        for log in sonuc.get('islem_loglari', []):
            st.code(f"[LOG] {log}")
