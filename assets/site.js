/* Tons do desenho, formulário do WhatsApp e, se houver ENDPOINT, código de
 * atendimento (ex.: BL7F3K) para quem chega por anúncio do Google (gclid). */
(function () {
  "use strict";
  var ENDPOINT = document.currentScript.getAttribute("data-endpoint");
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

  function avisar(servico) {
    (window.dataLayer = window.dataLayer || []).push({
      event: "whatsapp_click", servico: servico, origem_anuncio: dados.gclid ? "google_ads" : "outra"
    });
  }

  document.querySelectorAll("a[data-wa]").forEach(function (a) {
    if (sufixo) a.href += encodeURIComponent(sufixo);
    a.addEventListener("click", function () { avisar(a.dataset.servico); });
  });

  document.querySelectorAll("input[name=tom]").forEach(function (r) {
    function pintar() { if (r.checked) r.closest(".sorriso").style.setProperty("--tom", r.value); }
    r.addEventListener("change", pintar);
    pintar();
  });

  // O botão flutuante só aparece depois da abertura, que já tem o próprio botão.
  var hero = document.querySelector(".hero"), flut = document.querySelector(".flutuante");
  if (hero && flut && window.IntersectionObserver) new IntersectionObserver(function (e) {
    flut.classList.toggle("oculto", e[0].isIntersecting);
  }).observe(hero);

  var form = document.getElementById("form-agendar");
  if (form) form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var envio = document.getElementById("wa-envio");
    var aviso = document.getElementById("form-aviso");
    var nome = form.nome.value.trim().replace(/\s+/g, " ");
    var proc = form.procedimento.value;
    if (nome.length < 2) {
      aviso.textContent = "Informe seu nome para continuar.";
      form.nome.focus();
      return;
    }
    aviso.textContent = "";
    envio.href = envio.href.split("?")[0] + "?text=" + encodeURIComponent(
      "Olá! Me chamo " + nome + ". Vim pelo site da Clínica Bethânia Luna e gostaria de agendar uma avaliação" +
      (proc ? " de " + proc : "") + "." + sufixo);
    avisar(proc || "outro");
    envio.click();
  });
})();
