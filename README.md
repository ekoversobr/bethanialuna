# Clínica Bethânia Luna: site

Site estático (GitHub Pages). Gerenciado pela Ekoverso.

- Textos e dados: `_fonte/conteudo.py`. Depois de editar, rode `python3 _fonte/gerar_site.py`. Não edite os HTML à mão.
- Visual: `assets/site.css`. Comportamento: `assets/site.js`.
- **Medição:** o clique no WhatsApp envia a conversão "Contato" do Google Ads (`ads_id` e `ads_contato`), uma por visita.
- **Opcional:** criar Tag Manager e planilha próprios da clínica e preencher `gtm` e `endpoint`. Se usar o Tag Manager, não repetir nele a conversão "Contato". Não usar os da Eko Dental.
- Publicidade odontológica: nome e CRO da responsável técnica em todas as páginas; sem preço, desconto ou promessa de resultado.
- A nota do Google na página principal é fixa: atualizar `google_*` de tempos em tempos.
