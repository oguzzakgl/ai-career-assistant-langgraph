# careerAssistant/graph.py
from langgraph.graph import StateGraph, END
from careerAssistant.state import CareerState
from careerAssistant.agents import analiz_et_cv_ve_ilan, olustur_yol_haritasi

def kur_kariyer_grafigi():
    """
    LangGraph StateGraph akışını kuran ve derleyen fonksiyon.
    Döngü: analiz_et_cv_ve_ilan -> olustur_yol_haritasi -> END
    """
    # 1. StateGraph nesnesini CareerState ile ilklendiriyoruz
    workflow = StateGraph(CareerState)
    
    # 2. Düğümleri ekliyoruz (add_state değil, add_node kullanılır)
    workflow.add_node("CV_Analizi", analiz_et_cv_ve_ilan)
    workflow.add_node("Yol_Haritasi", olustur_yol_haritasi)
    
    # 3. Giriş noktasını belirliyoruz
    workflow.set_entry_point("CV_Analizi")
    
    # 4. Bağlantıları kuruyoruz (add.edge değil, add_edge kullanılır)
    workflow.add_edge("CV_Analizi", "Yol_Haritasi")
    workflow.add_edge("Yol_Haritasi", END) # END düğümü add_node ile eklenmez, doğrudan kullanılır
    
    # 5. Derleyip döndürüyoruz
    return workflow.compile()