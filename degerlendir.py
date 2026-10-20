# careerAssistant/degerlendir.py
from dotenv import load_dotenv
# API key'lerin ilk olarak yüklenmesi zorunludur:
load_dotenv()

import os
import sys
import types
import langchain_google_vertexai
# 📌 Ragas'ın eski LangChain sürümüne bağımlı olmasından kaynaklanan VertexAI import hatasını dinamik yama (monkey patch) ile çözüyoruz:
mock_module = types.ModuleType("langchain_community.chat_models.vertexai")
mock_module.ChatVertexAI = langchain_google_vertexai.ChatVertexAI
sys.modules["langchain_community.chat_models.vertexai"] = mock_module

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# Gemini API anahtarı eşleme
if "GEMINI_API_KEY" in os.environ and "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]

# RAG ve Grafiği çalıştırmak için gerekli importlar
from careerAssistant.graph import kur_kariyer_grafigi
from careerAssistant.rag_engine import hazirla_retriever

def calistir_degerlendirme():
    print("1. Ajan akisi tetikleniyor ve veriler toplaniyor...")
    
    # Test girdilerimiz (main.py ile ayni)
    cv_yolu = "C:/Users/ouz/Desktop/portfolyo/public/Oguz_Kaan_Akgul_CV.pdf"
    is_ilani = """GENEL NITELIKLER
                Bilgisayar Muhendisligi, Yazilim Muhendisligi veya ilgili bolumlerden mezun olmak
                Benzer bir iste en az 5 yil deneyim sahibi olmak
                Python, REST API, SQL ve NoSQL veri tabanlari konusunda deneyim sahibi olmak
                Makine ogrenmesi ve veri bilimi sureclerine hakim olmak
                Git ve CI/C, Microservices, Docker ve Container teknolojileri konusunda bilgi sahibi olmak
                Generative AI Yetkinlikleri, OpenAI, Azure OpenAI, Anthropic Claude veya Gemini API deneyimine sahip olmak
                Otonom karar mekanizmalari ve agent mimarileri konusunda bilgi sahibi olmak"""
                
    # RAG ile veritabanından çekilen dökümanları (contexts) elde ediyoruz
    retriever = hazirla_retriever(cv_yolu)
    belgeler = retriever.invoke("Adayin yetkinlikleri ve is deneyimleri")
    context_metinleri = [doc.page_content for doc in belgeler]
    
    # LangGraph akışını çalıştırıp nihai cevabı alıyoruz
    app = kur_kariyer_grafigi()
    sonuc = app.invoke({
        "cv_yolu": cv_yolu,
        "is_ilani": is_ilani,
        "github_repo_url": "https://github.com/oguzzakgl/ai-research-assistant-langgraph",
        "islem_loglari": []
    })
    
    # Ajanın ürettiği birleşik cevap metni
    ajan_cevabi = (
        f"Uygunluk Skoru: {sonuc.get('uygunluk_skoru')}/100\n"
        f"Eksik Beceriler: {', '.join(sonuc.get('eksik_beceriler', []))}\n"
        f"Degisim Onerileri: {sonuc.get('degisim_onerileri')}"
    )
    
    # Ragas için veri setini (Dataset) hazırlıyoruz
    test_verisi = {
        "question": [is_ilani],
        "contexts": [context_metinleri],
        "answer": [ajan_cevabi],
        # İdeal referans cevabımız (Ground Truth)
        "ground_truth": ["Aday RAG, LangGraph ve GenAI konularında çok güçlü, ancak NoSQL ve CI/CD konularında eksik."]
    }
    
    dataset = Dataset.from_dict(test_verisi)
    
    print("2. Deferlendirici LLM (Gemini) hazirlaniyor...")
    # Ragas'ın değerlendirme yaparken kullanacağı Gemini modelleri
    eval_llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        temperature=0.0
    )
    eval_embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
    
    # 📌 Gemini'ın yanıtlarındaki markdown (```json ... ```) kod bloklarını temizleyen sınıf seviyesinde yama (Pydantic __setattr__ engeline takılmamak için):
    original_invoke = ChatGoogleGenerativeAI.invoke
    def patched_invoke(self, *args, **kwargs):
        response = original_invoke(self, *args, **kwargs)
        content = response.content
        if isinstance(content, str):
            cleaned = content.strip()
            if cleaned.startswith("```json"):
                cleaned = cleaned[7:]
            elif cleaned.startswith("```"):
                cleaned = cleaned[3:]
            if cleaned.endswith("```"):
                cleaned = cleaned[:-3]
            response.content = cleaned.strip()
        return response
    ChatGoogleGenerativeAI.invoke = patched_invoke
    
    # Ragas metriklerinin beynini Gemini olarak ayarlıyoruz
    faithfulness.llm = eval_llm
    answer_relevancy.llm = eval_llm
    answer_relevancy.embeddings = eval_embeddings
    
    print("3. Ragas metrikleri hesaplaniyor (Faithfulness & Answer Relevancy)...")
    # Değerlendirmeyi çalıştırıyoruz
    degerlendirme_sonucu = evaluate(
        dataset=dataset,
        metrics=[faithfulness, answer_relevancy]
    )
    
    print("\n==================================================")
    print("🧪 RAGAS DEGERLENDIRME RAPORU")
    print("==================================================")
    # Hata almamak için tüm Ragas sonuç nesnesini doğrudan yazdırıyoruz (içindeki ortalama skorları gösterir)
    print(degerlendirme_sonucu)
    print("==================================================")

if __name__ == "__main__":
    calistir_degerlendirme()
