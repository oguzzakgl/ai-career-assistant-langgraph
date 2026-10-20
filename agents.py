# careerAssistant/agents.py
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from careerAssistant.state import CareerState
from careerAssistant.prompts import CV_ANALISTI_PROMPT, YOL_HARITASI_PROMPT
from careerAssistant.rag_engine import hazirla_retriever

# Global LLM ve Parser tanımlamaları
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.2)
str_parser = StrOutputParser()

class CVUygunlukAnalizi(BaseModel):
    """
    CV ve iş ilanı analizi için yapılandırılmış çıktı şeması.
    """
    uygunluk_skoru: int = Field(description="CV ve iş ilanı arasındaki 1-100 arası uygunluk skoru")
    eksik_beceriler: list[str] = Field(description="İş ilanında olup CV'de bulunmayan veya zayıf olan teknik/sosyal yetkinlikler")
    degisim_onerileri: str = Field(description="CV'yi ilana daha uygun hale getirmek için yapılması gereken spesifik değişiklik önerileri")


# CVUygunlukAnalizi şemasına uygun parser
pydantic_parser = PydanticOutputParser(pydantic_object=CVUygunlukAnalizi)


def analiz_et_cv_ve_ilan(state: CareerState) -> dict:
    """
    1. CV'yi RAG retriever ile okur ve içeriği çeker.
    2. CV_ANALISTI_PROMPT ve pydantic_parser'ı kullanarak uygunluk analizi yapar.
    3. Sonucu state'e kaydeder ve günlüğü (loglar) günceller.
    """
    retriever = hazirla_retriever(state["cv_yolu"])
    belgeler = retriever.invoke("Adayın yetkinlikleri ve iş deneyimleri")
    cv_icerigi = "\n".join([doc.page_content for doc in belgeler])

    zincir = CV_ANALISTI_PROMPT | llm | pydantic_parser
    sonuc = zincir.invoke({
        "cv_icerigi": cv_icerigi,
        "is_ilani": state["is_ilani"],
        "format_instructions": pydantic_parser.get_format_instructions()
    })

    return {
        "uygunluk_skoru": sonuc.uygunluk_skoru,
        "eksik_beceriler": sonuc.eksik_beceriler,
        "degisim_onerileri": sonuc.degisim_onerileri,
        "islem_loglari": ["CV ve İş İlanı analizi tamamlandı."]
    }


def olustur_yol_haritasi(state: CareerState) -> dict:
    """
    1. State içindeki 'eksik_beceriler' listesini okur.
    2. YOL_HARITASI_PROMPT ve llm kullanarak kişiselleştirilmiş bir çalışma planı üretir.
    3. Sonucu state'e kaydeder ve günlüğü (loglar) günceller.
    """
    zincir = YOL_HARITASI_PROMPT | llm | str_parser
    yol_haritasi = zincir.invoke({
        "is_ilani": state["is_ilani"],
        "eksik_beceriler": state["eksik_beceriler"]
    })

    return {
        "yol_haritasi": yol_haritasi,
        "islem_loglari": ["Kişiselleştirilmiş yol haritası oluşturuldu."]
    }
