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


def dente(x, y, w, h, canino=False):
    """Contorno de um dente da frente: mais estreito na gengiva, borda arredondada."""
    a, r = w * .13, w * .2
    d = f"M{x+a:.1f} {y+h*.3:.1f}C{x+a:.1f} {y-h*.07:.1f} {x+w-a:.1f} {y-h*.07:.1f} {x+w-a:.1f} {y+h*.3:.1f}"
    if canino:
        d += (f"C{x+w:.1f} {y+h*.55:.1f} {x+w:.1f} {y+h*.68:.1f} {x+w*.98:.1f} {y+h*.8:.1f}"
              f"C{x+w*.95:.1f} {y+h*.92:.1f} {x+w*.68:.1f} {y+h:.1f} {x+w*.5:.1f} {y+h:.1f}"
              f"C{x+w*.32:.1f} {y+h:.1f} {x+w*.05:.1f} {y+h*.92:.1f} {x+w*.02:.1f} {y+h*.8:.1f}"
              f"C{x:.1f} {y+h*.68:.1f} {x:.1f} {y+h*.55:.1f} {x+a:.1f} {y+h*.3:.1f}Z")
    else:
        d += (f"C{x+w:.1f} {y+h*.55:.1f} {x+w:.1f} {y+h*.7:.1f} {x+w:.1f} {y+h-r:.1f}"
              f"Q{x+w:.1f} {y+h:.1f} {x+w-r:.1f} {y+h:.1f}L{x+r:.1f} {y+h:.1f}Q{x:.1f} {y+h:.1f} {x:.1f} {y+h-r:.1f}"
              f"C{x:.1f} {y+h*.7:.1f} {x:.1f} {y+h*.55:.1f} {x+a:.1f} {y+h*.3:.1f}Z")
    return d


def sorriso():
    pecas = [(6, 6, 100, 202, True), (110, 30, 94, 184, False), (208, 14, 128, 220, False),
             (340, 14, 128, 220, False), (472, 30, 94, 184, False), (570, 6, 100, 202, True)]
    out = ""
    for x, y, w, h, c in pecas:
        d = dente(x, y + 6, w, h, c)
        out += (f'<path class="tom" d="{d}"/><path fill="url(#vol)" d="{d}"/><path fill="url(#borda)" d="{d}"/>'
                f'<path d="M{x+w*.3:.0f} {y+h*.3:.0f}q-{w*.07:.0f} {h*.2:.0f} 0 {h*.4:.0f}" fill="none" stroke="#fff" '
                f'stroke-opacity=".75" stroke-width="{w*.07:.0f}" stroke-linecap="round"/>')
    return f"""<div class="sorriso">
      <svg viewBox="0 0 676 246" role="img" aria-label="Ilustração dos seis dentes da frente">
        <defs>
          <linearGradient id="vol"><stop offset="0" stop-color="#7a4a1e" stop-opacity=".2"/><stop offset=".25" stop-color="#7a4a1e" stop-opacity="0"/><stop offset=".75" stop-color="#7a4a1e" stop-opacity="0"/><stop offset="1" stop-color="#7a4a1e" stop-opacity=".24"/></linearGradient>
          <linearGradient id="borda" x2="0" y2="1"><stop offset="0" stop-color="#8a5526" stop-opacity=".2"/><stop offset=".3" stop-color="#8a5526" stop-opacity="0"/><stop offset=".82" stop-color="#9fb4c4" stop-opacity="0"/><stop offset="1" stop-color="#9fb4c4" stop-opacity=".5"/></linearGradient>
        </defs>
        {out}
      </svg>
      <fieldset class="tons">
        <legend>Experimente um tom</legend>
        <label><input type="radio" name="tom" value="#f1dfbd"><span>Natural</span></label>
        <label><input type="radio" name="tom" value="#f8eedb" checked><span>Claro</span></label>
        <label><input type="radio" name="tom" value="#fdfbf6"><span>Bem claro</span></label>
      </fieldset>
      <p class="aviso-ilustra">Desenho ilustrativo. O tom e o formato são definidos com a dentista.</p>
    </div>"""


def cabeca(titulo, desc, caminho, p, classe="", ld=True):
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
        "image": C["url_base"] + "assets/compartilhar.png", "telephone": "+" + C["whatsapp"],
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
<meta name="theme-color" content="#e2ab76">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(titulo)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C["url_base"]}assets/compartilhar.png">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}assets/site.css?v={versao("site.css")}">
{ldj}<script src="{p}assets/site.js?v={versao("site.js")}" data-endpoint="{E(C["endpoint"])}" data-contato="{E(C["ads_contato"])}" defer></script>
</head>
<body class="{classe}">
{ns}"""


def marca(p):
    return f'<a class="marca" href="{p or "./"}" aria-label="{C["nome"]}, página inicial"><small>Clínica</small>Bethânia Luna</a>'


def topo(p):
    return f"""<header class="topo in">
  {marca(p)}
  <nav aria-label="Menu"><a href="{p}#facetas">Facetas</a><a href="{p}#tratamentos">Tratamentos</a><a href="{p}#onde-estamos">Onde estamos</a>{botao("WhatsApp", p, "btn btn-topo")}</nav>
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
        "", "") + f"""<div class="abertura">
{topo("")}<section class="hero in">
    <div class="hero-texto">
      <h1>Facetas em resina em João Pessoa</h1>
      <p class="lead">Sorrisos que unem naturalidade, estética e propósito, com a {E(C["rt_nome"])}, na orla de Manaíra.</p>
      {botao("Agendar pelo WhatsApp")}
      <p class="nota-google"><a href="{C["google_link"]}" target="_blank" rel="noopener">Nota {C["google_nota"]} no Google, com {C["google_avaliacoes"]} avaliações</a> <span>({C["google_data"]})</span></p>
    </div>
    {sorriso()}
</section>
</div>
<main>
<section class="secao in facetas" id="facetas">
    <h2>Antes de fazer facetas, tire suas dúvidas</h2>
    <div class="faq">
{faq}
    </div>
</section>
<section class="secao in" id="tratamentos">
    <h2>Principais tratamentos</h2>
    <ul class="tratamentos">
{linhas}
    </ul>
    <p class="outros">Também fazemos <a href="reabilitacao-oral/">reabilitação oral</a> e <a href="clareamento-dental/">clareamento dental</a>.</p>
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
  <div class="in">
    <h2>Na orla de Manaíra</h2>
    <div class="orla-dados">
      <p><strong>Endereço</strong>{E(C["rua"])}<br>{E(C["bairro"])}, {E(C["cidade"])} - {E(C["uf"])}<br>CEP {E(C["cep"])}</p>
      <p><strong>Horário</strong>{horario}</p>
      <p><strong>Responsável técnica</strong>{E(C["rt_nome"])}<br>{E(C["rt_cargo"])}, {E(CRO)}</p>
    </div>
    <p class="acoes">{botao("Agendar pelo WhatsApp")}<a class="btn btn-linha" href="{MAPA}" target="_blank" rel="noopener">Ver no mapa</a></p>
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
    escrever("assets/favicon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#e2ab76"/><path fill="#fff" d="{dente(17, 9, 30, 46)}"/></svg>\n')
    escrever(".nojekyll", "")


if __name__ == "__main__":
    inicial()
    for t in TODOS:
        servico(t)
    privacidade()
    extras()
    print("Site gerado.")
    if not C["rt_cro"]:
        print("ATENÇÃO: falta o CRO em _fonte/conteudo.py. Não publique sem ele.")
