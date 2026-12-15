/* Page de vente : film et barre de commande mobile */
(function () {
  var v = document.getElementById("pub"), fr = v.parentNode, bar = document.querySelector(".lp-bar");
  document.querySelectorAll("[data-film-play]").forEach(function (b) { b.addEventListener("click", function () { v.muted = false; v.play(); }); });
  v.addEventListener("play", function () { fr.classList.add("is-playing"); });
  ["pause", "ended"].forEach(function (n) { v.addEventListener(n, function () { fr.classList.remove("is-playing"); }); });
  var loop = document.getElementById("loop");
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) { loop.removeAttribute("autoplay"); loop.pause(); }
  if ("IntersectionObserver" in window) {
    var vis = new Map();
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { vis.set(x.target, x.isIntersecting); });
      var hide = Array.from(vis.values()).some(Boolean);
      bar.classList.toggle("is-on", !hide); bar.inert = hide; bar.setAttribute("aria-hidden", hide);
    });
    document.querySelectorAll(".lp-hero, #formules, .lp-end, .lp-ftr").forEach(function (el) { io.observe(el); });
  }
})();
