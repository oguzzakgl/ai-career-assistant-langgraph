# 🗺️ careerAsistant - Geliştirme Yol Haritası

Bu döküman, **AI Kariyer ve Başvuru Asistanı** projesini hangi sırayla kodlaman gerektiğini ve kodlarken hangi dosyaları referans alabileceğini gösterir.

---

## 📅 UYGULAMA SIRASI (STEP-BY-STEP IMPLEMENTATION)

### Adım 1: Durum Yapısının Kurulması (`state.py`)

- **Görev**: Ajanların ortak durumunu yöneten `CareerState` adlı `TypedDict` modelini kur. İşlem loglarını kaydetmek için reducer fonksiyonu ekle.
- **Referans Dosya**: [state_derinlesme.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/state_derinlesme.py#L49-L57) ve [langgraph_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/langgraph_tekrar.py#L16-L19)

### Adım 2: RAG Veritabanı Altyapısı (`rag_engine.py`)

- **Görev**: Yüklenen CV ve doküman PDF'lerini okuyan, parçalayan ve ChromaDB veritabanında arama getirecek retriever nesnesini oluşturan fonksiyonu yaz.
- **Referans Dosya**: [rag_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/rag_tekrar.py#L38-L55)

### Adım 3: Prompt Şablonlarının Tanımlanması (`prompts.py`)

- **Görev**: CV Analisti ve Yol Haritası Planlayıcısı için sistem prompt'larını ve Pydantic format yönergelerini içerecek şablonları tasarla.
- **Referans Dosya**: [langchain_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/langchain_tekrar.py#L65-L73)

### Adım 4: Uzman Ajan Düğümleri (`agents.py`)

- **Görev**: `state` parametresi alıp, ilgili LLM çağrılarını yapan ve güncellenen state verisini dict olarak dönen düğüm (node) fonksiyonlarını yaz.
- **Referans Dosya**: [langgraph_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/langgraph_tekrar.py#L27-L40) ve [langchain_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/langchain_tekrar.py#L51-L81)

### Adım 5: Grafik Akışı (`graph.py`)

- **Görev**: Düğümleri ekleyip (`add_node`), düz ve koşullu yolları bağlayarak grafiği derle (`compile`).
- **Referans Dosya**: [langgraph_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/langgraph_tekrar.py#L71-L94)

### Adım 6: Arayüz ve Başlatıcı (`main.py`)

- **Görev**: Kullanıcıdan CV yolunu ve iş ilanını alıp `app.invoke()` ile grafiği tetikleyen CLI kodlarını yaz.
- **Referans Dosya**: [langgraph_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/langgraph_tekrar.py#L90-L95) ve [rag_tekrar.py](file:///c:/Users/ouz/Desktop/reborn/faz5_langgraph/rag_tekrar.py#L84-L97)

---

## 🛠️ GELİŞTİRME PRENSİPLERİ

1.  **Fonksiyon isimleri fiille başlasın**: `hazirla_retriever`, `analiz_et_cv`, `olustur_yol_haritasi`.
2.  **Global değişken kullanımı**: `llm`, `embeddings` ve `parser` nesnelerini dosya başında tek seferlik tanımla.
3.  **Kademeli Test**: Her adımı yazdıktan sonra `main.py` üzerinden test ederek ilerle.
