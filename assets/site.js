/* Formulário do WhatsApp e, se houver ENDPOINT, código de
 * atendimento (ex.: BL7F3K) para quem chega por anúncio do Google (gclid). */
(function () {
  "use strict";
  var ENDPOINT = document.currentScript.getAttribute("data-endpoint");
  var CONTATO = document.currentScript.getAttribute("data-contato");
  var CHAVE = "bethanialuna_atendimento";
  var dados = {};

  if (ENDPOINT) {
    try { dados = JSON.parse(localStorage.getItem(CHAVE) || "{}"); } catch (e) { dados = {}; }
    if (dados.criado && Date.now() - dados.criado > 90 * 864e5) dados = {};
    var gclid = new URLSearchParams(location.search).get("gclid");
    if (gclid && gclid !== dados.gclid) {
      var letras = "ABCDEFGHJKMNPQRSTUVWXYZ23456789", c = "BL";
      for (var i = 0; i < 4; i++) c += letras.charAt(Math.floor(Math.random() * letras.length));
      dados = { codigo: c, gclid: gclid, criado: Date.now() };
      fetch(ENDPOINT, {
        method: "POST", mode: "no-cors", keepalive: true,
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify({ codigo: c, gclid: gclid, pagina: location.pathname })
      }).catch(function () {});
    }
    try { localStorage.setItem(CHAVE, JSON.stringify(dados)); } catch (e) { /* navegação privada */ }
  }
  var sufixo = dados.codigo ? " (cód. " + dados.codigo + ")" : "";

  var contou = false;
  function avisar(servico) {
    (window.dataLayer = window.dataLayer || []).push({
      event: "whatsapp_click", servico: servico, origem_anuncio: dados.gclid ? "google_ads" : "outra"
    });
    // Conversão "Contato" do Google Ads: no máximo uma por visita (aba).
    if (!CONTATO || contou || typeof window.gtag !== "function") return;
    contou = true;
    try {
      if (sessionStorage.getItem("bethanialuna_contato")) return;
      sessionStorage.setItem("bethanialuna_contato", "1");
    } catch (e) { /* navegação privada */ }
    window.gtag("event", "conversion", { send_to: CONTATO });
  }

  document.querySelectorAll("a[data-wa]").forEach(function (a) {
    if (sufixo) a.href += encodeURIComponent(sufixo);
    a.addEventListener("click", function () { avisar(a.dataset.servico); });
  });

  var form = document.getElementById("form-agendar");
  if (form) form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var envio = document.getElementById("wa-envio");
    var nome = form.nome.value.trim().replace(/\s+/g, " ");
    var proc = form.procedimento.value;
    envio.href = envio.href.split("?")[0] + "?text=" + encodeURIComponent(
      "Olá! " + (nome ? "Me chamo " + nome + ". " : "") + "Vim pelo site da Clínica Bethânia Luna e gostaria de agendar uma avaliação" +
      (proc ? " de " + proc : "") + "." + sufixo);
    avisar(proc || "outro");
    envio.click();
  });

  // Página /links/: selo "Aberto agora / Fechado" pelo horário de João Pessoa.
  // Seg–Qui 8h–12h e 14h–19h; Sex 8h–12h e 14h–18h.
  var status = document.getElementById("lk-status");
  if (status) {
    try {
      var partes = {};
      new Intl.DateTimeFormat("en-CA", {
        timeZone: "America/Fortaleza", hour: "2-digit", minute: "2-digit", weekday: "short", hour12: false
      }).formatToParts(new Date()).forEach(function (p) { partes[p.type] = p.value; });
      var min = (parseInt(partes.hour, 10) % 24) * 60 + parseInt(partes.minute, 10);
      var fim = { Mon: 1140, Tue: 1140, Wed: 1140, Thu: 1140, Fri: 1080 }[partes.weekday];
      var aberto = !!fim && ((min >= 480 && min < 720) || (min >= 840 && min < fim));
      status.textContent = aberto ? "Aberto agora" : "Fechado agora · deixe sua mensagem";
      status.className = "lk-status " + (aberto ? "aberto" : "fechado");
      status.hidden = false;
    } catch (e) { /* navegador antigo: sem selo */ }
  }
})();
