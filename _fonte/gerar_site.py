#!/usr/bin/env python3
"""Gera o site da Clínica Bethânia Luna. Uso, na raiz: python3 _fonte/gerar_site.py"""
import hashlib
import html
import json
import os
import sys
from urllib.parse import quote, urlparse

sys.dont_write_bytecode = True
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "_fonte"))
from conteudo import CLINICA as C, TRATAMENTOS, SECUNDARIOS, PERGUNTAS, MSG_HOME  # noqa: E402

E = html.escape
TODOS = TRATAMENTOS + SECUNDARIOS
CRO = C["rt_cro"] or "CRO-PB a confirmar"
ENDERECO = f'{C["rua"]}, {C["bairro"]}, {C["cidade"]} - {C["uf"]}, CEP {C["cep"]}'
MAPA = "https://www.google.com/maps/search/?api=1&query=" + quote(f'{C["nome"]}, {ENDERECO}')


def versao(arq):
    with open(os.path.join(RAIZ, "assets", arq), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def escrever(rel, txt):
    destino = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(txt)


def icone_wa(p, t):
    return f'<img src="{p}assets/whatsapp-glyph-white.svg" alt="" width="{t}" height="{t}">'


def botao(texto, p="", classe="btn"):
    return (f'<a class="{classe}" href="https://wa.me/{C["whatsapp"]}?text={quote(MSG_HOME)}" target="_blank" '
            f'rel="noopener" data-wa data-servico="pagina principal">{icone_wa(p, 22)}<span>{E(texto)}</span></a>')


def cabeca(titulo, desc, caminho, p, classe="", ld=True, noindex=False):
    url = C["url_base"] + caminho
    gtm = ns = ""
    if C["gtm"]:
        gtm = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
               "var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;"
               "j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);"
               f"}})(window,document,'script','dataLayer','{C['gtm']}');</script>\n")
        ns = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={C["gtm"]}" height="0" width="0" style="display:none"></iframe></noscript>\n'
    ads = ""
    if C["ads_id"]:
        # Sem sinais de personalização: site de saúde não deve alimentar remarketing.
        ads = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["ads_id"]}"></script>\n'
               "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
               "gtag('js',new Date());gtag('set','allow_ad_personalization_signals',false);"
               f"gtag('config','{C['ads_id']}');</script>\n")
    dados = {
        "@context": "https://schema.org", "@type": "Dentist", "name": C["nome"], "url": C["url_base"],
        "image": C["url_base"] + "assets/compartilhar.jpg", "telephone": "+" + C["whatsapp"],
        "sameAs": ["https://www.instagram.com/" + C["instagram"] + "/"],
        "address": {"@type": "PostalAddress", "streetAddress": C["rua"], "addressLocality": C["cidade"],
                    "addressRegion": C["uf"], "postalCode": C["cep"], "addressCountry": "BR"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": a, "closes": f}
            for d, a, f in [(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "08:00", "12:00"),
                            (["Monday", "Tuesday", "Wednesday", "Thursday"], "14:00", "19:00"),
                            (["Friday"], "14:00", "18:00")]],
    }
    ldj = f'<script type="application/ld+json">{json.dumps(dados, ensure_ascii=False)}</script>\n' if ld else ""
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
{gtm}{ads}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titulo)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">\n' if noindex else ""}<meta name="theme-color" content="#0f2b33">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(titulo)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C["url_base"]}assets/compartilhar.jpg">
<meta property="og:locale" content="pt_BR">
<link rel="preload" href="{p}assets/bodoni-moda.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}assets/site.css?v={versao("site.css")}">
{ldj}<script src="{p}assets/site.js?v={versao("site.js")}" data-endpoint="{E(C["endpoint"])}" data-contato="{E(C["ads_contato"])}" defer></script>
</head>
<body class="{classe}">
{ns}"""


def marca(p):
    return f'<a class="marca" href="{p or "./"}" aria-label="{C["nome"]}, página inicial">Bethânia Luna<small>Odontologia estética</small></a>'


def topo(p):
    return f"""<header class="topo in">
  {marca(p)}
  <nav aria-label="Menu"><a href="{p}#tratamentos">Tratamentos</a><a href="{p}#facetas">Facetas</a><a href="{p}#onde-estamos">Onde estamos</a>{botao("Agendar", p, "btn btn-topo")}</nav>
</header>
"""


def rodape(p):
    return f"""<footer class="rodape">
  <div class="in">
    <p class="rodape-nome">{E(C["nome"])}</p>
    <p>{E(ENDERECO)}</p>
    <p>Responsável técnica: {E(C["rt_nome"])}, {E(C["rt_cargo"].lower())}, {E(CRO)}</p>
    <p>WhatsApp {E(C["telefone_exibicao"])}</p>
    <p><a href="https://www.instagram.com/{C["instagram"]}/" target="_blank" rel="noopener">Instagram</a> <a href="{p}privacidade/">Política de privacidade</a></p>
  </div>
</footer>
{botao("Agendar pelo WhatsApp", p, "btn flutuante")}
</body>
</html>
"""


def inicial():
    linhas = "\n".join(f'      <li><a href="{t["slug"]}/"><strong>{E(t["nome"])}</strong><span>{E(t["sub"])}</span></a></li>'
                       for t in TRATAMENTOS)
    faq = "\n".join(f"      <details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in PERGUNTAS)
    horario = "<br>".join(E(h) for h in C["horario"])
    escrever("index.html", cabeca(
        f'Facetas em resina em {C["cidade"]} | {C["nome"]}',
        f'Facetas em resina e odontologia em {C["bairro"]}, {C["cidade"]}. Agende sua avaliação com a {C["rt_nome"]} pelo WhatsApp.',
        "", "") + f"""{topo("")}<div class="abertura">
  <div class="hero">
    <h1>Facetas em resina em João Pessoa</h1>
    <p class="lead">Sorrisos com naturalidade e propósito, planejados pela {E(C["rt_nome"])} na orla de Manaíra.</p>
    <div class="hero-acoes">
      {botao("Agendar pelo WhatsApp")}
      <a class="nota-google" href="{C["google_link"]}" target="_blank" rel="noopener"><span class="estrelas" aria-hidden="true">★★★★★</span><span><b>{C["google_nota"]}</b> no Google<br>{C["google_avaliacoes"]} avaliações</span></a>
    </div>
  </div>
  <picture class="hero-foto">
    <source media="(min-width: 900px)" srcset="assets/fotos/entrada-vertical.webp" width="766" height="1280">
    <img src="assets/fotos/entrada.webp" width="1280" height="852" alt="Entrada da Clínica Bethânia Luna, com colunas brancas e o mar de Manaíra ao fundo" fetchpriority="high">
  </picture>
</div>
<main>
<section class="secao tratamentos-secao" id="tratamentos">
  <div class="in">
    <h2>Tratamentos</h2>
    <ul class="tratamentos">
{linhas}
    </ul>
    <p class="outros">Também fazemos <a href="reabilitacao-oral/">reabilitação oral</a> e <a href="clareamento-dental/">clareamento dental</a>.</p>
  </div>
</section>
<section class="dra" id="a-dentista">
  <div class="in dra-grade">
    <img src="assets/fotos/dra-bethania.webp" width="150" height="150" alt="{E(C["rt_nome"])}" loading="lazy">
    <blockquote>Cada tratamento começa por uma conversa: examinar, explicar as opções e montar o plano certo para o seu sorriso.</blockquote>
    <p class="dra-nome"><strong>{E(C["rt_nome"])}</strong>{E(C["rt_cargo"])}, {E(CRO)}</p>
  </div>
</section>
<section class="secao in facetas" id="facetas">
    <h2>Antes de fazer facetas, tire suas dúvidas</h2>
    <div class="faq">
{faq}
    </div>
</section>
<section class="secao passos">
  <div class="in">
    <h2>Como agendar</h2>
    <ol>
      <li><strong>Chame no WhatsApp</strong>Diga qual tratamento procura.</li>
      <li><strong>Marque a avaliação</strong>A equipe combina o melhor horário com você.</li>
      <li><strong>Converse com a dentista</strong>Ela examina, explica as opções e monta o plano para o seu caso.</li>
    </ol>
  </div>
</section>
<section class="orla" id="onde-estamos">
  <img class="orla-foto" src="assets/fotos/fachada.webp" width="1280" height="852" alt="Fachada da clínica na Av. João Maurício, 1259" loading="lazy">
  <div class="orla-texto">
    <h2>Na orla de Manaíra</h2>
    <div class="orla-dados">
      <p><strong>Endereço</strong>{E(C["rua"])}<br>{E(C["bairro"])}, {E(C["cidade"])} - {E(C["uf"])}<br>CEP {E(C["cep"])}</p>
      <p><strong>Horário</strong>{horario}</p>
    </div>
    <p class="acoes">{botao("Agendar pelo WhatsApp", "", "btn btn-claro")}<a class="btn btn-linha" href="{MAPA}" target="_blank" rel="noopener">Ver no mapa</a></p>
  </div>
</section>
</main>
""" + rodape(""))


def servico(t):
    p = "../"
    ops = "\n".join(f'        <option value="{E(x["servico_msg"])}"{" selected" if x is t else ""}>{E(x["nome"])}</option>' for x in TODOS)
    escrever(f'{t["slug"]}/index.html', cabeca(
        f'{t["nome"]} em {C["bairro"]}, {C["cidade"]} | {C["nome"]}',
        f'{t["nome"]} em {C["bairro"]}, {C["cidade"]}. Agende sua avaliação na {C["nome"]} pelo WhatsApp.',
        t["slug"] + "/", p, "lp") + f"""<main class="lp-card">
  {marca(p)}
  <h1>{E(t["nome"])} em {E(C["bairro"])}</h1>
  <p class="lead">{E(t["sub"])}</p>
  <form id="form-agendar" novalidate>
    <label for="nome">Seu nome (opcional)</label>
    <input id="nome" name="nome" autocomplete="given-name" maxlength="60">
    <label for="procedimento">Tratamento</label>
    <select id="procedimento" name="procedimento">
{ops}
        <option value="">Outro tratamento</option>
    </select>
    <button type="submit" class="btn">{icone_wa(p, 22)}<span>Agendar pelo WhatsApp</span></button>
  </form>
  <a id="wa-envio" hidden href="https://wa.me/{C["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a>
  <p class="lp-nota">O WhatsApp abre com a mensagem pronta. É só enviar.</p>
  <p class="lp-rodape">{E(C["rua"])}, {E(C["bairro"])}, {E(C["cidade"])} - {E(C["uf"])}<br>{"<br>".join(E(h) for h in C["horario"])}<br>Responsável técnica: {E(C["rt_nome"])}, {E(C["rt_cargo"].lower())}, {E(CRO)}<br><a href="{p}privacidade/">Política de privacidade</a></p>
</main>
</body>
</html>
""")


def privacidade():
    p = "../"
    med = ""
    if C["endpoint"]:
        med += "<h2>Cliques em anúncios</h2><p>Se você chega por um anúncio do Google, o site cria um código de atendimento, guarda no seu navegador por até 90 dias e o inclui na mensagem do WhatsApp. O código, o identificador do clique e a página visitada vão para uma planilha de acesso restrito da clínica e da agência, sem nome nem telefone. Isso mostra quais anúncios geram atendimento.</p>"
    if C["ads_id"]:
        med += "<h2>Cookies e medição de anúncios</h2><p>O site usa a tag do Google Ads para saber quais anúncios levam a um clique no botão do WhatsApp. Ela pode gravar cookies e enviar ao Google dados como a página visitada, o endereço IP, informações do navegador e o identificador do clique no anúncio. O nome que você digita e a conversa no WhatsApp não são enviados ao Google pelo site. A personalização de anúncios está desativada nessa tag. Você pode bloquear ou apagar os cookies no navegador; o botão do WhatsApp continua funcionando. Saiba <a href=\"https://policies.google.com/technologies/partner-sites?hl=pt-BR\">como o Google usa esses dados</a>.</p>"
    if C["gtm"]:
        med += "<h2>Cookies</h2><p>O site usa o Google Tag Manager e ferramentas de medição do Google, que podem gravar cookies. Você pode bloqueá-los no navegador.</p>"
    if not med:
        med = "<h2>Cookies</h2><p>Este site não usa cookies nem ferramentas de rastreamento.</p>"
    escrever("privacidade/index.html", cabeca(f'Política de privacidade | {C["nome"]}', f'Como o site da {C["nome"]} trata as informações de quem o visita.', "privacidade/", p, ld=False) + topo(p) + f"""<main class="in texto">
<h1>Política de privacidade</h1>
<p>Última atualização: 8 de dezembro de 2026.</p>
<h2>O que você informa</h2>
<p>O nome e o tratamento escolhidos nas páginas de agendamento servem só para montar a mensagem do WhatsApp. O site não grava esses dados. O contato começa quando você envia a mensagem.</p>
{med}
<h2>Conversas pelo WhatsApp</h2>
<p>São usadas para atendimento e agendamento. Informações clínicas são tratadas na consulta, com sigilo profissional.</p>
<h2>Seus direitos</h2>
<p>Pela Lei Geral de Proteção de Dados (Lei nº 13.709/2018), você pode pedir acesso, correção ou exclusão dos seus dados pelo WhatsApp {E(C["telefone_exibicao"])}.</p>
<h2>Responsável</h2>
<p>{E(C["nome"])}, {E(ENDERECO)}.</p>
</main>
""" + rodape(p))


# Ícones de linha (24x24, traço) usados na /links/.
_ICONES = {
    "dente": '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7 .5 3 1 6.5 2.8 6.5 1.6 0 1.7-4.5 4.2-4.5s2.6 4.5 4.2 4.5c1.8 0 2.3-3.5 2.8-6.5.5-2.5 2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
    "raio": '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7 .5 3 1 6.5 2.8 6.5 1.6 0 1.7-4.5 4.2-4.5s2.6 4.5 4.2 4.5c1.8 0 2.3-3.5 2.8-6.5.5-2.5 2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/><path d="M12.8 6.5 10.6 10h2.8l-2.2 3.5"/>',
    "implante": '<path d="M6 3.5h12c0 3-2 4.5-6 4.5S6 6.5 6 3.5z"/><path d="M9 10h6M9.5 13h5M10 16h4M10.5 19h3"/><path d="M12 8v13"/>',
    "brilho": '<path d="M10 3l1.6 4.4L16 9l-4.4 1.6L10 15l-1.6-4.4L4 9l4.4-1.6z"/><path d="M17.5 13.5l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/>',
    "sorriso": '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 13.5a4.5 4.5 0 0 0 7 0"/><path d="M9 9.5h.01M15 9.5h.01"/>',
    "prancheta": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 11l2 2 4-4M9 17h6"/>',
    "estrela": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "site": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
    "insta": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
    "rota": '<path d="M3 11l18-8-8 18-2-8z"/>',
    "tel": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "seta": '<path d="m9 6 6 6-6 6"/>',
    "pin": '<path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}

# Cartões da /links/: (nome, subtítulo, trecho da mensagem, ícone, cor).
SERVICOS_LINKS = [
    ("Facetas em Resina", "Cor e formato dos dentes", "facetas em resina", "brilho", "areia"),
    ("Implantes", "Reponha dentes perdidos", "implante dentário", "implante", "mar"),
    ("Próteses", "Opção indicada para o seu caso", "prótese dentária", "sorriso", "salvia"),
    ("Tratamento de Canal", "Mantenha o dente natural", "tratamento de canal", "raio", "rosa"),
    ("Extração de Siso", "Siso doendo ou sem espaço", "extração de siso", "dente", "mar"),
    ("Avaliação Geral", "Consulta, check-up e orçamento", "check-up geral", "prancheta", "areia"),
]
MSG_INSTAGRAM = f'Olá! Vim pelo Instagram da {C["nome"]} e gostaria de agendar uma avaliação'


def ico(nome, tam=22):
    return (f'<svg aria-hidden="true" viewBox="0 0 24 24" width="{tam}" height="{tam}" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{_ICONES[nome]}</svg>')


def wa(msg):
    return f'https://wa.me/{C["whatsapp"]}?text={quote(msg)}'


def pagina_links():
    """Link da bio do Instagram (mesmo modelo da Eko Dental). Uso: python3 _fonte/gerar_site.py links"""
    p = "../"
    seta = f'<span class="lk-seta">{ico("seta", 18)}</span>'
    servicos = "\n".join(
        f"""      <a class="lk-serv" href="{wa(f'{MSG_INSTAGRAM} de {m}.')}" target="_blank" rel="noopener" data-wa data-servico="links: {E(m)}">
        <span class="lk-ico c-{cor}">{ico(i)}</span>
        <strong>{E(n)}</strong>
        <small>{E(sub)}</small>
        {seta}
      </a>""" for n, sub, m, i, cor in SERVICOS_LINKS)
    corpo = f"""<main class="lk">
  <header class="lk-topo">
    <span class="lk-logo" aria-hidden="true">BL</span>
    <h1>{E(C["nome"])}</h1>
    <p class="lk-chamada">Odontologia estética · Manaíra, {E(C["cidade"])}</p>
    <p class="lk-end">{ico("pin", 16)}<span>{E(C["rua"])} · Orla de {E(C["bairro"])}</span></p>
    <ul class="lk-chips">
      <li id="lk-status" class="lk-status" hidden></li>
      <li>{ico("relogio", 15)}<span>Seg–Qui 8h–12h e 14h–19h · Sex até 18h</span></li>
    </ul>
  </header>

  <section class="lk-principal" aria-label="Contato">
    <div class="lk-prova">
      <img src="{p}assets/fotos/dra-bethania.webp" width="58" height="58" alt="{E(C["rt_nome"])}">
      <div class="lk-prova-texto">
        <strong>{E(C["rt_nome"])}</strong>
        {E(C["rt_cargo"])} · {E(CRO)}
        <div class="lk-prova-links">
          <a href="{C["google_link"]}" target="_blank" rel="noopener"><span class="estrelas" aria-hidden="true">★★★★★</span><span><b>{C["google_nota"]}</b> no Google · {C["google_avaliacoes"]} avaliações</span></a>
          <a href="https://www.instagram.com/{C["instagram_dra"]}/" target="_blank" rel="noopener">{ico("insta", 15)}<span><b>{C["instagram_dra_seguidores"]}</b> seguidores · @{C["instagram_dra"]}</span></a>
        </div>
      </div>
    </div>
    <a class="lk-wa" href="{wa(MSG_INSTAGRAM + '.')}" target="_blank" rel="noopener" data-wa data-servico="links: principal">
      <span class="lk-wa-ico">{icone_wa(p, 26)}</span>
      <span class="lk-wa-txt"><strong>Agendar pelo WhatsApp</strong><small>Recepção · {E(C["telefone_exibicao"])}</small></span>
      <span class="lk-seta">{ico("seta", 20)}</span>
    </a>
    <div class="lk-duo">
      <a class="lk-sec" href="{MAPA}" target="_blank" rel="noopener">{ico("rota", 18)}<span>Como chegar</span></a>
      <a class="lk-sec" href="tel:+{C["whatsapp"]}">{ico("tel", 18)}<span>Ligar agora</span></a>
    </div>
  </section>

  <section aria-labelledby="lk-serv-titulo">
    <h2 id="lk-serv-titulo" class="lk-rotulo">Escolha seu atendimento odontológico</h2>
    <div class="lk-grade">
{servicos}
    </div>
  </section>

  <section aria-labelledby="lk-mais-titulo">
    <h2 id="lk-mais-titulo" class="lk-rotulo">Conheça mais</h2>
    <a class="lk-linha lk-ouro" href="{C["google_link"]}" target="_blank" rel="noopener">
      <span class="lk-ico c-areia">{ico("estrela")}</span>
      <span class="lk-linha-txt"><strong>Avaliações no Google</strong><small>Veja relatos reais de pacientes</small></span>
      {seta}
    </a>
    <a class="lk-linha" href="https://www.instagram.com/{C["instagram"]}/" target="_blank" rel="noopener">
      <span class="lk-ico c-rosa">{ico("insta")}</span>
      <span class="lk-linha-txt"><strong>Instagram da clínica</strong><small>@{C["instagram"]}</small></span>
      {seta}
    </a>
    <a class="lk-linha" href="{p}">
      <span class="lk-ico c-mar">{ico("site")}</span>
      <span class="lk-linha-txt"><strong>Ver site completo</strong><small>Tratamentos, localização e como agendar</small></span>
      {seta}
    </a>
  </section>

  <footer class="lk-rodape">
    <p>{E(C["nome"])} · {E(ENDERECO)}</p>
    <p>Responsável técnica: {E(C["rt_nome"])}, {E(C["rt_cargo"].lower())} ({E(CRO)}) · <a href="{p}privacidade/">Privacidade</a></p>
  </footer>
</main>
</body>
</html>
"""
    escrever("links/index.html", cabeca(
        f'{C["nome"]} | Links',
        f'Agende na {C["nome"]}, odontologia estética em {C["bairro"]}, {C["cidade"]}: WhatsApp, como chegar, tratamentos e avaliações.',
        "links/", p, "pagina-links", noindex=True) + corpo)


def extras():
    base = urlparse(C["url_base"]).path or "/"
    escrever("404.html", f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Página não encontrada | {C["nome"]}</title><link rel="stylesheet" href="{base}assets/site.css"></head>
<body><main class="in texto"><h1>Página não encontrada</h1><p><a href="{base}">Ir para a página inicial</a></p></main></body></html>
""")
    urls = [""] + [t["slug"] + "/" for t in TODOS] + ["privacidade/"]
    escrever("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
             + "".join(f'  <url><loc>{C["url_base"]}{u}</loc></url>\n' for u in urls) + "</urlset>\n")
    escrever("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {C['url_base']}sitemap.xml\n")
    escrever("assets/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0f2b33"/><text x="32" y="43" text-anchor="middle" font-family="Didot,Bodoni 72,Georgia,serif" font-size="30" fill="#f6f5f1">BL</text></svg>\n')
    escrever(".nojekyll", "")


if __name__ == "__main__":
    if sys.argv[1:] == ["links"]:
        pagina_links()
        print("Página /links/ gerada.")
        sys.exit()
    inicial()
    for t in TODOS:
        servico(t)
    privacidade()
    pagina_links()
    extras()
    print("Site gerado.")
    if not C["rt_cro"]:
        print("ATENÇÃO: falta o CRO em _fonte/conteudo.py. Não publique sem ele.")
