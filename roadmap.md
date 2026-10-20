# 🗺️ careerAssistant - Geliştirme Yol Haritası

Bu döküman, **AI Kariyer ve Başvuru Asistanı** projesini hangi sırayla kodlaman gerektiğini ve kodlarken hangi dosyaları referans alabileceğini gösterir.

---

## 📅 UYGULAMA SIRASI (STEP-BY-STEP IMPLEMENTATION)

### Adım 1: Durum Yapısının Kurulması (`state.py`)

- **Görev**: Ajanların ortak durumunu yöneten `CareerState` adlı `TypedDict` modelini kur. İşlem loglarını kaydetmek için reducer fonksiyonu ekle.
- **Referans Dosya**: [04_langgraph_state_ve_reducers.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/04_langgraph_state_ve_reducers.py#L49-L57) ve [03_langgraph_sayac_dongusu.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/03_langgraph_sayac_dongusu.py#L16-L19)

### Adım 2: RAG Veritabanı Altyapısı (`rag_engine.py`)

- **Görev**: Yüklenen CV ve doküman PDF'lerini okuyan, parçalayan ve ChromaDB veritabanında arama getirecek retriever nesnesini oluşturan fonksiyonu yaz.
- **Referans Dosya**: [02_rag_ve_chromadb.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/02_rag_ve_chromadb.py#L38-L55)

### Adım 3: Prompt Şablonlarının Tanımlanması (`prompts.py`)

- **Görev**: CV Analisti ve Yol Haritası Planlayıcısı için sistem prompt'larını ve Pydantic format yönergelerini içerecek şablonları tasarla.
- **Referans Dosya**: [01_langchain_temelleri.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/01_langchain_temelleri.py#L65-L73)

### Adım 4: Uzman Ajan Düğümleri (`agents.py`)

- **Görev**: `state` parametresi alıp, ilgili LLM çağrılarını yapan ve güncellenen state verisini dict olarak dönen düğüm (node) fonksiyonlarını yaz.
- **Referans Dosya**: [03_langgraph_sayac_dongusu.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/03_langgraph_sayac_dongusu.py#L27-L40) ve [01_langchain_temelleri.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/01_langchain_temelleri.py#L51-L81)

### Adım 5: Grafik Akışı (`graph.py`)

- **Görev**: Düğümleri ekleyip (`add_node`), düz ve koşullu yolları bağlayarak grafiği derle (`compile`).
- **Referans Dosya**: [03_langgraph_sayac_dongusu.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/03_langgraph_sayac_dongusu.py#L71-L94)

### Adım 6: Arayüz ve Başlatıcı (`main.py`)

- **Görev**: Kullanıcıdan CV yolunu ve iş ilanını alıp `app.invoke()` ile grafiği tetikleyen CLI kodlarını yaz.
- **Referans Dosya**: [03_langgraph_sayac_dongusu.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/03_langgraph_sayac_dongusu.py#L90-L95) ve [02_rag_ve_chromadb.py](file:///c:/Users/ouz/Desktop/reborn/05_langgraph_ajanlari/02_rag_ve_chromadb.py#L84-L97)

---

## 🛠️ GELİŞTİRME PRENSİPLERİ

1.  **Fonksiyon isimleri fiille başlasın**: `hazirla_retriever`, `analiz_et_cv`, `olustur_yol_haritasi`.
2.  **Global değişken kullanımı**: `llm`, `embeddings` ve `parser` nesnelerini dosya başında tek seferlik tanımla.
3.  **Kademeli Test**: Her adımı yazdıktan sonra `main.py` üzerinden test ederek ilerle.
