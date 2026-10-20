# careerAssistant/prompts.py
from langchain_core.prompts import ChatPromptTemplate

# CV ve İş İlanı Analiz promptu şablonu
CV_ANALISTI_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Sen uzman bir İK ve teknik işe alım analistisin. Kullanıcının CV'sini "
    "ve başvurmak istediği iş ilanını incele."),
    ("user", "CV: {cv_icerigi}\n\nİş İlanı: {is_ilani}\n\nUyman gereken JSON format "
             "yönergeleri:\n{format_instructions}")
])

# Kişiselleştirilmiş çalışma planı/yol haritası promptu şablonu
YOL_HARITASI_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Sen kıdemli bir yazılım mühendisi ve kariyer koçusun. Kullanıcının "
    "eksik becerilerine göre kişiselleştirilmiş bir çalışma planı oluştur."),
    ("user", "İş İlanı: {is_ilani}\n\nEksik Beceriler: {eksik_beceriler}\n\nLütfen "
    "adımlar halinde bir yol haritası ve kaynak önerileri hazırla.")
])
