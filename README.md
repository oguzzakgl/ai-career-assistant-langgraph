# AI Career Assistant & Job Matcher (LangGraph + RAG)

Bu proje, adayın CV'sini (PDF), başvurmak istediği iş ilanını ve (isteğe bağlı olarak) GitHub reposunu analiz ederek uygunluk skoru çıkaran, eksik teknik becerileri belirleyen, CV iyileştirme önerileri sunan ve kişiselleştirilmiş bir çalışma planı (yol haritası) oluşturan otonom bir AI backend ve arayüz sistemidir.

## 🚀 Öne Çıkan Özellikler

*   **LangGraph Ajan Mimarisi:** Süreçleri doğrusal bir akış şeması (StateGraph) ile yönetir. Durum (State) tabanlı karar mekanizması ve log reducer'lar içerir.
*   **RAG (Retrieval-Augmented Generation):** Adayın CV PDF dosyasını yükleyip ChromaDB vektör veritabanına indeksler ve akıllı arama (retrieval) ile analiz ajanlarına besler.
*   **Structured LLM Outputs (Pydantic):** Ajan analizleri Gemini API kullanılarak Pydantic doğrulamasıyla güvenli JSON formatında alınır.
*   **MLOps İzlenebilirlik (Arize Phoenix):** OpenTelemetry standartlarında, ajan adımlarını, prompt şablonlarını ve token maliyetlerini canlı görsel arayüzden (`localhost:6006`) izleme imkanı sunar.
*   **Streamlit Kullanıcı Arayüzü:** Dosya yükleme, ilan yapıştırma ve görsel analiz raporlama sunan modern bir arayüz.

## 🏗️ Sistem Mimarisi

```mermaid
graph TD
    A[Kullanıcı CV PDF + İş İlanı] --> B[RAG Engine]
    B -->|Parçalama ve Embedding| C[(Chroma Vektör DB)]
    C -->|Bağlam Sorgulama| D[LangGraph Akışı]
    D -->|Düğüm 1| E[CV Analiz Ajanı]
    E -->|Structured Output| F[Uyuşma Skoru & Eksik Beceriler]
    F -->|Düğüm 2| G[Yol Haritası Ajanı]
    G -->|Markdown Çıktı| H[Kişiselleştirilmiş Çalışma Planı]
    D -->|Tracing| I[Arize Phoenix Server]
```

## 🛠️ Teknoloji Yığını

*   **Yapay Zeka / Ajan:** LangGraph, LangChain, Gemini API (gemini-2.5-flash)
*   **Vektör Depolama:** ChromaDB, Google Generative AI Embeddings
*   **İzlenebilirlik (Observability):** Arize Phoenix, OpenTelemetry
*   **Arayüz:** Streamlit
*   **Dil:** Python 3.13+

## ⚙️ Kurulum ve Çalıştırma

### 1. Depoyu Klonlayın
```bash
git clone https://github.com/oguzzakgl/ai-career-assistant-langgraph.git
cd ai-career-assistant-langgraph
```

### 2. Bağımlılıkları Yükleyin
```bash
pip install -r requirements.txt
```

### 3. Çevre Değişkenlerini Ayarlayın
Ana dizinde `.env` dosyası oluşturup Gemini API anahtarınızı girin:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Phoenix Tracing Sunucusunu Başlatın (MLOps)
Ajan adımlarını görsel izlemek için başka bir terminalde Phoenix sunucusunu başlatın:
```bash
python -m phoenix.server.main serve
```

### 5. Streamlit Uygulamasını Başlatın
```bash
streamlit run app.py
```
Tarayıcınızda otomatik olarak `http://localhost:8501` adresi açılacaktır.

---

*Bu proje, modern LLM ekosistemi, RAG mimarileri ve MLOps standartları göz önüne alınarak bir AI Engineer portföyü için geliştirilmiştir.*
