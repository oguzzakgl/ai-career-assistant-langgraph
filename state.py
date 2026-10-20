# careerAssistant/state.py
from typing import Annotated, TypedDict
from typing_extensions import TypedDict

def birlestir_loglari(eski_loglar: list, yeni_loglar: list) -> list:
    """
    Süreç loglarını birleştiren reducer fonksiyonu.
    """
    if eski_loglar is None:
        eski_loglar = []
    if yeni_loglar is None:
        yeni_loglar = []
    return eski_loglar + yeni_loglar


class CareerState(TypedDict):
    """
    AI Kariyer ve Başvuru Asistanının durum (state) şeması.
    """
    # Girdiler
    cv_yolu: str
    is_ilani: str
    github_repo_url: str  # Kullanıcının inceletmek istediği GitHub repo adresi
    
    # Çıktılar (Analiz sonuçları)
    uygunluk_skoru: int
    eksik_beceriler: list[str]
    degisim_onerileri: str
    kod_analiz_ozeti: str  # GitHub reposundan elde edilen kod inceleme analizi
    yol_haritasi: str
    
    # Süreç Takibi (Reducer ile birleşen liste)
    islem_loglari: Annotated[list[str], birlestir_loglari]
