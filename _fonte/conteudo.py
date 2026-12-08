# Conteúdo do site da Clínica Bethânia Luna.
# Edite aqui e rode `python3 _fonte/gerar_site.py` na raiz do repositório.

CLINICA = {
    "nome": "Clínica Bethânia Luna",
    "whatsapp": "5583996960496",
    "telefone_exibicao": "(83) 99696-0496",
    "rua": "Av. João Maurício, 1259",
    "bairro": "Manaíra",
    "cidade": "João Pessoa",
    "uf": "PB",
    "cep": "58038-100",
    "rt_nome": "Dra. Bethânia Luna",
    "rt_cargo": "Cirurgiã-dentista",
    "rt_cro": "",  # OBRIGATÓRIO antes de publicar. Ex.: "CRO-PB 0000"
    "horario": ["Segunda a quinta, 8h às 12h e 14h às 19h", "Sexta, 8h às 12h e 14h às 18h"],
    "google_nota": "5,0",
    "google_avaliacoes": "209",
    "google_data": "dezembro de 2026",
    "google_link": "https://share.google/DyBjAniiO3bAxb5ix",
    "instagram": "clinicabethanialuna",
    "url_base": "https://ekoversobr.github.io/bethanialuna/",
    "gtm": "",       # contêiner próprio da clínica (não usar o da Eko Dental)
    "endpoint": "",  # App da Web da planilha própria da clínica
}

TRATAMENTOS = [
    {"slug": "facetas-em-resina", "nome": "Facetas em resina", "servico_msg": "facetas em resina",
     "sub": "Ajuste a cor, o formato e pequenos espaços dos dentes da frente."},
    {"slug": "reabilitacao-oral", "nome": "Reabilitação oral", "servico_msg": "reabilitação oral",
     "sub": "Para dentes desgastados, quebrados ou perdidos: um plano para a boca toda."},
    {"slug": "protese-dentaria", "nome": "Prótese dentária", "servico_msg": "prótese dentária",
     "sub": "Reponha dentes perdidos com a opção indicada para o seu caso."},
    {"slug": "implantes-dentarios", "nome": "Implantes dentários", "servico_msg": "implante dentário",
     "sub": "Uma solução fixa para o lugar do dente que falta."},
    {"slug": "clareamento-dental", "nome": "Clareamento dental", "servico_msg": "clareamento dental",
     "sub": "Clareie os dentes com orientação da dentista."},
    {"slug": "tratamento-de-canal", "nome": "Tratamento de canal", "servico_msg": "tratamento de canal",
     "sub": "Trate o dente por dentro e mantenha o seu dente natural."},
]

PERGUNTAS = [
    ("O que é a faceta em resina?",
     "É uma camada de resina aplicada e esculpida sobre a frente do dente para mudar cor, formato ou fechar pequenos espaços."),
    ("Precisa desgastar o dente?",
     "Depende do caso. Em muitos, o desgaste é pequeno ou nem é necessário. A dentista confirma na avaliação."),
    ("Quanto tempo dura?",
     "Varia com a mordida, os hábitos e os cuidados de cada pessoa. A resina pede manutenção e polimento de tempos em tempos."),
    ("Serve para todo mundo?",
     "Não. Cárie, gengiva inflamada ou bruxismo, por exemplo, podem precisar de tratamento ou controle antes."),
]

MSG_HOME = "Olá! Vim pelo site da Clínica Bethânia Luna e gostaria de agendar uma avaliação."
