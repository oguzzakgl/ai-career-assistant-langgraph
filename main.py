# careerAssistant/main.py
from dotenv import load_dotenv
# 📌 API Key'lerin diğer modüllerdeki (rag_engine vb.) importlar tetiklenmeden önce yüklenmesi şarttır:
load_dotenv()

import phoenix as px
from openinference.instrumentation.langchain import LangChainInstrumentor

# 📌 Arize Phoenix panelini baslatip dinlemeye aliyoruz:
# (Phoenix sunucusunu arka planda calistirdigimiz icin kod icinde tekrar launch_app demiyoruz, sadece register ile OpenTelemetry kaydini yapiyoruz)
print("Phoenix Tracing baglantisi kuruluyor...")
from phoenix.otel import register
register(project_name="career-assistant")
LangChainInstrumentor().instrument()

import os
from careerAssistant.graph import kur_kariyer_grafigi


# API Key check
if "GEMINI_API_KEY" in os.environ and "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]


if __name__ == "__main__":
    print("AI Kariyer ve Basvuru Asistani Baslatiliyor...\n")
    
    app = kur_kariyer_grafigi()
    
    # 📌 CV'nin bilgisayardaki gerçek mutlak yolu (portfolyo klasörü altından çekiyoruz):
    cv_yolu = "C:/Users/ouz/Desktop/portfolyo/public/Oguz_Kaan_Akgul_CV.pdf"
    
    # 📌 Çok satırlı (multiline) metinler için tek tırnak yerine üç tırnak (triple quotes) kullanmalıyız:
    is_ilani = """GENEL NITELIKLER
                Bilgisayar Muhendisligi, Yazilim Muhendisligi veya ilgili bolumlerden mezun olmak
                Benzer bir iste en az 5 yil deneyim sahibi olmak
                Python, REST API, SQL ve NoSQL veri tabanlari konusunda deneyim sahibi olmak
                Makine ogrenmesi ve veri bilimi sureclerine hakim olmak
                Git ve CI/C, Microservices, Docker ve Container teknolojileri konusunda bilgi sahibi olmak
                Generative AI Yetkinlikleri, OpenAI, Azure OpenAI, Anthropic Claude veya Gemini API deneyimine sahip olmak
                Otonom karar mekanizmalari ve agent mimarileri konusunda bilgi sahibi olmak
                GOREV TANIMI
                LLM (Large Language Model) tabanli uygulamalar gelistirmek
                Agentic AI mimarileri tasarlamak ve gelistirmek
                AI Agent, Multi-Agent ve Workflow Orchestration cozumleri olusturmak
                RAG (Retrieval Augmented Generation) mimarileri gelistirmek
                Kurumsal bilgi kaynaklari ile AI sistemlerini entegre etmek
                Chatbot, VoiceAgent ve Copilot uygulamalarinin gelistirilmesinde gorev almak
                Makine ogrenmesi modelleri gelistirmek, egitmek ve iyilestirmek
                Prompt Engineering ve Context Engineering calismalari yurutmek
                    API entegrasyonlari ve mikroservis gelistirmeleri gerceklestirmek
                AI cozumlerinin performansini, dogrulugunu ve guvenilirligini olcmek
                Yeni AI teknolojilerini arastirmak ve PoC (Proof of Concept) calismalari hazirlamak
                Azure AI, OpenAI ve benzeri platformlar uzerinde cozumler gelistirmek
                AI cozumlerini uretim ortaminda devreye almak ve operasyonel takibini yapmak"""
                
    sonuc = app.invoke({
        "cv_yolu": cv_yolu,
        "is_ilani": is_ilani,
        "github_repo_url": "https://github.com/oguzzakgl/ai-research-assistant-langgraph",
        "islem_loglari": [] # Başlangıçta boş log listesi veriyoruz
    })

    # Analiz sonuçlarını ekrana yazdıralım (ASCII güvenli format):
    print("\n==================================================")
    print("ANALIZ SONUCLARI")
    print("==================================================")
    print(f"UYGUNLUK SKORU: {sonuc.get('uygunluk_skoru')}/100")
    print("\nEKSIK TEKNIK BECERILER:")
    for beceri in sonuc.get('eksik_beceriler', []):
        print(f"  - {beceri}")
    print("\nCV IYILESTIRME ONERILERI:")
    print(sonuc.get('degisim_onerileri'))
    print("\nYOL HARITASI:")
    print(sonuc.get('yol_haritasi'))
    print("\nISLEM ADIMLARI:")
    for log in sonuc.get('islem_loglari', []):
        print(f"  [LOG] {log}")
    print("==================================================")