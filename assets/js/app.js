/* VK Swiss v2 — vitrine : storytelling 3D au scroll, navigation type application, conseiller local. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var BASE = document.documentElement.getAttribute("data-base") || "";
  var D = window.VK || {};
  var TEL = "+41792890449", TEL_TXT = "+41 79 289 04 49";
  var RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var clamp = function (x, a, b) { return Math.max(a, Math.min(b, x)); };

  /* ---------- Storytelling au scroll ---------- */
  var stories = [];
  function pad(n) { return ("00" + n).slice(-3); }
  function Story(el) {
    var st = { el: el, stage: $(".story__stage", el), cv: $(".story__cv", el), fx: $(".story__fx", el), obj: $(".story__obj", el),
      base: el.getAttribute("data-story"), n: +el.getAttribute("data-frames") || 72, fto: +el.getAttribute("data-framesto") || 1,
      kind: el.getAttribute("data-fx"), imgs: [], objImgs: [], loaded: false, p: -1, visible: false,
      chs: $$(".ch", el), labs: $$(".story__lab", el), fin: $(".fin", el), prog: $(".story__prog", el) };
    st.ctx = st.cv.getContext("2d");
    st.variant = function () { return (innerWidth <= 860 || innerHeight > innerWidth) ? "m/" : "d/"; };
    st.load = function () {
      if (st.loaded) return; st.loaded = true;
      var vd = document.createElement("video");
      vd.muted = true; vd.playsInline = true; vd.preload = "auto"; vd.setAttribute("playsinline", ""); vd.setAttribute("muted", "");
      vd.src = st.base + st.variant().replace("/", "") + ".mp4";
      st.vd = vd; st.seeking = false; st.want = 0;
      vd.addEventListener("loadeddata", function () { st.ready = true; el.classList.add("is-ready"); paint(st); });
      vd.addEventListener("seeked", function () { st.seeking = false; paint(st); if (Math.abs(vd.currentTime - st.want) > 0.03) seek(st); });
      vd.load();
      if (st.obj) {
        var on = +st.obj.getAttribute("data-objframes") || 24, ob = st.obj.getAttribute("data-obj");
        for (var j = 0; j < on; j++) (function (j) { var im = new Image(); im.onload = function () { st.objImgs[j] = im; }; im.src = ob + pad(j) + ".webp"; })(j);
        st.on = on;
      }
    };
    st.resize = function () {
      var r = st.stage.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2);
      st.cv.width = Math.round(r.width * dpr); st.cv.height = Math.round(r.height * dpr);
      if (st.fx) { st.fx.width = Math.round(r.width * Math.min(dpr, 1.5)); st.fx.height = Math.round(r.height * Math.min(dpr, 1.5)); }
      if (st.obj) { var o = st.obj.getBoundingClientRect(); st.obj.width = Math.round(o.width * dpr); st.obj.height = Math.round(o.height * dpr); }
      st.p = -1; draw(st, true);
    };
    return st;
  }
  function seek(st) { var vd = st.vd; if (!vd || !st.ready || st.seeking || !vd.duration) return; var t = Math.min(vd.duration - 0.02, st.want); if (Math.abs(vd.currentTime - t) < 0.02) return; st.seeking = true; vd.currentTime = t; }
  function paint(st) { if (!st.vd || !st.ready) return; st.ctx.clearRect(0, 0, st.cv.width, st.cv.height); cover(st.ctx, st.vd, st.cv.width, st.cv.height, st.zoom || 1); }
  function nearest(arr, i, n) { if (arr[i]) return arr[i]; for (var d = 1; d < n; d++) { if (arr[i - d]) return arr[i - d]; if (arr[i + d]) return arr[i + d]; } return null; }
  function cover(ctx, im, w, h, z) {
    var iw = im.videoWidth || im.width, ih = im.videoHeight || im.height; if (!iw) return;
    var s = Math.max(w / iw, h / ih) * (z || 1), dw = iw * s, dh = ih * s;
    ctx.drawImage(im, (w - dw) / 2, (h - dh) / 2, dw, dh);
  }
  function seg(p, a, b) { return clamp((p - a) / (b - a), 0, 1); }
  function draw(st, force) {
    var r = st.el.getBoundingClientRect(), total = r.height - innerHeight;
    var p = clamp(-r.top / (total || 1), 0, 1);
    if (!force && Math.abs(p - st.p) < 0.0005) return; st.p = p;
    // vidéo image par image
    var fp = clamp(p / st.fto, 0, 1);
    st.zoom = 1 + 0.06 * fp;
    if (st.vd && st.vd.duration) { st.want = fp * st.vd.duration; if (Math.abs(st.vd.currentTime - st.want) > 0.03) seek(st); else if (force) paint(st); }
    // plans laboratoire
    st.labs.forEach(function (l, i) {
      var a = +l.dataset.from, b = +l.dataset.to, t = seg(p, a, b), last = b >= 0.999;
      var op = p < a ? 0 : Math.min(1, t / 0.16) * (last ? 1 : Math.min(1, (1 - t) / 0.16));
      l.style.opacity = op.toFixed(3); l.style.transform = "scale(" + (1.04 + 0.14 * t).toFixed(4) + ") translateY(" + (-2 * t).toFixed(2) + "%)";
    });
    // chapitres
    st.chs.forEach(function (c, i) {
      var a = +c.dataset.from, b = +c.dataset.to, t = seg(p, a, b), last = i === st.chs.length - 1;
      var fin = i === 0 ? 1 : Math.min(1, t / 0.22), fout = last ? 1 : Math.min(1, (1 - t) / 0.2);
      var op = (p < a && i > 0) || (p > b && !last) ? 0 : fin * fout;
      c.style.opacity = op.toFixed(3);
      var y = (1 - fin) * 46 - (1 - fout) * 46;
      c.style.transform = (c.classList.contains("ch--c") && innerWidth > 860 ? "translate(-50%,-40%) " : "") + "translateY(" + y.toFixed(1) + "px)";
    });
    // coffret 3D Blender
    if (st.obj && st.on) {
      var oa = +st.obj.dataset.objfrom, ob = +st.obj.dataset.objto, ot = seg(p, oa, ob), oi = Math.round(ot * (st.on - 1));
      st.obj.style.opacity = (p < oa ? 0 : Math.min(1, (p - oa) / 0.04)).toFixed(3);
      var oim = nearest(st.objImgs, oi, st.on), octx = st.obj.getContext("2d");
      if (oim) { octx.clearRect(0, 0, st.obj.width, st.obj.height); octx.drawImage(oim, 0, 0, st.obj.width, st.obj.height); }
    }
    // finale : la gamme
    if (st.fin) {
      var fa = +st.fin.dataset.from;
      $$(".fin__box", st.fin).forEach(function (bx, i) {
        var t = clamp((p - fa - i * 0.018) / 0.1, 0, 1), e = 1 - Math.pow(1 - t, 3);
        bx.style.opacity = e.toFixed(3); bx.style.transform = "translateY(" + ((1 - e) * 60).toFixed(1) + "px) scale(" + (0.9 + 0.1 * e).toFixed(3) + ")";
      });
    }
    st.prog && st.prog.style.setProperty("--p", p.toFixed(4));
    st.el.classList.toggle("is-moving", p > 0.01);
  }

  /* particules d'ambiance (neige, poussière d'or, bokeh, étoiles, pétales) */
  function FX(st) {
    var c = st.fx; if (!c) return null;
    var x = c.getContext("2d"), P = [], kind = st.kind, mob = innerWidth <= 860;
    var N = { snow: 90, dust: 70, bokeh: 22, stars: 120, petals: 26 }[kind] || 40; if (mob) N = Math.round(N * 0.55);
    function spawn(init) {
      var w = c.width, h = c.height;
      return { x: Math.random() * w, y: init ? Math.random() * h : (kind === "dust" ? h + 10 : -10), r: kind === "bokeh" ? 8 + Math.random() * 34 : kind === "petals" ? 5 + Math.random() * 7 : 0.6 + Math.random() * 2.2,
        vx: (Math.random() - 0.5) * 0.3, vy: kind === "dust" ? -(0.15 + Math.random() * 0.4) : kind === "stars" ? 0 : kind === "bokeh" ? -(0.05 + Math.random() * 0.15) : 0.3 + Math.random() * 0.8,
        a: Math.random(), s: Math.random() * 6.28, rot: Math.random() * 6.28 };
    }
    for (var i = 0; i < N; i++) P.push(spawn(true));
    return function (t) {
      var w = c.width, h = c.height; x.clearRect(0, 0, w, h);
      P.forEach(function (q, i) {
        q.x += q.vx + Math.sin(t / 1800 + q.s) * (kind === "petals" ? 0.6 : 0.15); q.y += q.vy;
        if (q.y > h + 20 || q.y < -40 || q.x < -40 || q.x > w + 40) P[i] = spawn(false);
        var tw = kind === "stars" ? 0.35 + 0.65 * Math.abs(Math.sin(t / 900 + q.s)) : 1;
        if (kind === "bokeh") { var g = x.createRadialGradient(q.x, q.y, 0, q.x, q.y, q.r); g.addColorStop(0, "rgba(220,255,230,.16)"); g.addColorStop(1, "rgba(220,255,230,0)"); x.fillStyle = g; x.beginPath(); x.arc(q.x, q.y, q.r, 0, 6.283); x.fill(); return; }
        if (kind === "petals") { q.rot += 0.01; x.save(); x.translate(q.x, q.y); x.rotate(q.rot); x.fillStyle = "rgba(255,200,225,.75)"; x.beginPath(); x.ellipse(0, 0, q.r, q.r * 0.55, 0, 0, 6.283); x.fill(); x.restore(); return; }
        x.fillStyle = kind === "dust" ? "rgba(255,214,140," + (0.5 * tw) + ")" : "rgba(255,255,255," + (0.8 * tw) + ")";
        x.beginPath(); x.arc(q.x, q.y, q.r, 0, 6.283); x.fill();
      });
    };
  }

  if (!RM) {
    stories = $$(".story").map(Story);
    stories.forEach(function (st) { st.fxDraw = FX(st); });
    if ("IntersectionObserver" in window) {
      var sio = new IntersectionObserver(function (es) { es.forEach(function (e) { var st = stories.filter(function (s) { return s.el === e.target; })[0]; if (!st) return; st.visible = e.isIntersecting; if (e.isIntersecting) st.load(); }); }, { rootMargin: "100% 0px" });
      stories.forEach(function (st) { sio.observe(st.el); });
    } else stories.forEach(function (st) { st.visible = true; st.load(); });
    var resizeAll = function () { stories.forEach(function (st) { st.resize(); }); };
    addEventListener("resize", resizeAll); resizeAll();
    (function loop(t) {
      stories.forEach(function (st) { if (st.visible) { draw(st); st.fxDraw && st.fxDraw(t); } });
      requestAnimationFrame(loop);
    })(0);
  }

  /* ---------- En-tête transparent pendant le récit, opaque ensuite ---------- */
  var hdr = $(".hdr--over"), mt = $(".m-top--over"), firstStory = $(".story"), sc = $(".sticky-cta");
  function onScroll() {
    var lim = firstStory ? firstStory.offsetTop + firstStory.offsetHeight - 90 : 60, y = scrollY > lim;
    hdr && hdr.classList.toggle("is-solid", y); mt && mt.classList.toggle("is-solid", y);
    sc && sc.classList.toggle("is-on", y);
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* ---------- Menu « sheet » (mobile) ---------- */
  var sheet = $("#sheet");
  function sheetOpen(o) {
    if (!sheet) return; sheet.classList.toggle("is-open", o); o ? sheet.removeAttribute("inert") : sheet.setAttribute("inert", ""); sheet.setAttribute("aria-hidden", o ? "false" : "true");
    $$("[data-sheet-open]").forEach(function (b) { b.setAttribute("aria-expanded", o ? "true" : "false"); });
  }
  $$("[data-sheet-open]").forEach(function (b) { b.addEventListener("click", function () { sheetOpen(!sheet.classList.contains("is-open")); }); });
  $$("[data-sheet-close]").forEach(function (b) { b.addEventListener("click", function () { sheetOpen(false); }); });
  $$("#sheet a").forEach(function (a) { a.addEventListener("click", function () { sheetOpen(false); }); });

  /* ---------- Points de vente : recherche ---------- */
  var sq = $("#store-q"), scn = $("#store-canton");
  function filterStores() {
    var q = (sq && sq.value || "").toLowerCase().trim(), c = scn && scn.value || "";
    $$("[data-store]").forEach(function (s) { s.hidden = (c && s.getAttribute("data-canton") !== c) || (q && s.textContent.toLowerCase().indexOf(q) < 0); });
    $$("[data-canton-title]").forEach(function (t) { t.hidden = c && t.getAttribute("data-canton-title") !== c; });
  }
  sq && sq.addEventListener("input", filterStores); scn && scn.addEventListener("change", filterStores);

  /* ---------- Film ---------- */
  var pub = $("#pub"), vtt = $("#pub-vtt");
  if (pub && vtt) { try { var tr = document.createElement("track"); tr.kind = "captions"; tr.srclang = "fr"; tr.label = "Français"; tr.default = true;
    tr.src = URL.createObjectURL(new Blob([vtt.textContent.trim() + "\n"], { type: "text/vtt" })); pub.appendChild(tr); } catch (e) {} }
  if (pub) {
    var fr = pub.parentNode;
    $$("[data-film-play]").forEach(function (b) { b.addEventListener("click", function () { pub.muted = false; pub.play(); }); });
    pub.addEventListener("play", function () { fr.classList.add("is-playing"); });
    pub.addEventListener("pause", function () { fr.classList.remove("is-playing"); });
    pub.addEventListener("ended", function () { fr.classList.remove("is-playing"); });
  }

  /* ---------- Apparition au scroll ---------- */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
    $$(".rv").forEach(function (el) { io.observe(el); });
  } else { $$(".rv").forEach(function (el) { el.classList.add("in"); }); }

  /* ---------- Formulaires (démo maquette) ---------- */
  var params = new URLSearchParams(location.search);
  var subj = $("#form-field-sujet"); if (subj && params.get("sujet")) { var v = params.get("sujet"); if (![].some.call(subj.options, function (o) { return o.value === v; })) subj.add(new Option(v, v)); subj.value = v; }
  var msg = $("#form-field-message"); if (msg && params.get("msg")) msg.value = params.get("msg");
  $$("form[data-demo]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      var ok = f.querySelector("[data-ok]"); if (ok) { ok.hidden = false; ok.focus(); }
      f.querySelectorAll("input,textarea,select,button").forEach(function (x) { if (!x.closest("[data-ok]")) x.disabled = true; });
    });
  });

  /* ---------- Conseiller VK : chatbot local basé sur les contenus du site, sans avis médical ---------- */
  var ast = $("#ast"), body = ast && $(".ast__body", ast), form = ast && $("[data-ast-form]", ast), started = false;
  var KB = D.kb || [], STORES = D.stores || [];
  var STOP = "a au aux avec ce ces c cela comme dans de des du elle en est et etre il ils je j l la le les leur lui ma mais me mes moi mon ne nos notre nous on ou par pas pour qu que qui sa se ses son sur ta te tes toi ton tu un une vos votre vous y d s n m t est-ce quoi bonjour salut merci svp stp peut peux puis faut avoir fait faire bien tres plus quel quelle quels quelles comment pourquoi mal marche veux voudrais aimerais souhaite cherche savoir dire fait-il ca cest ai suis es sont avez".split(" ");
  var SYN = { stres: "stress", energ: "energie", vital: "vitalite", fatigu: "fatigue", creve: "fatigue", epuis: "fatigue", stresse: "stress", angoiss: "anxiete", dorm: "sommeil", dors: "sommeil", insomni: "sommeil",
    memoir: "memoire", concentr: "concentration", libid: "libido", muscl: "muscle", regl: "regles", menopaus: "menopause", immun: "immunite", articul: "articulation",
    enceint: "enceinte", allait: "allaitement", grosses: "grossesse", medic: "medicament", traitem: "traitement",
    cout: "prix", tarif: "prix", cher: "prix", achet: "acheter", command: "commander", livr: "livraison", pay: "paiement", paie: "paiement",
    pharma: "pharmacie", drogu: "droguerie", magasin: "pharmacie", trouv: "trouver",
    compos: "composition", ingredi: "ingredient", conti: "contient", allerg: "allergene", lactos: "lactose", prend: "prendre", pris: "prise", posolog: "posologie",
    ashwa: "ashwagandha", ashvagandha: "ashwagandha", withania: "ashwagandha", shila: "shilajit", mumijo: "shilajit", brahmi: "bacopa", bacop: "bacopa",
    shatav: "shatavari", tribul: "tribulus", curcum: "curcuma", turmeric: "curcuma", piperin: "curcuma", poivr: "curcuma", vegan: "vegan", vegetal: "vegetalien", vegetari: "vegetarien" };
  function norm(t) { return (t || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9\s-]/g, " "); }
  var EXACT = { pharmacien: "revendeur", pharmaciens: "revendeur", droguiste: "revendeur", revendre: "revendeur", revendeurs: "revendeur" };
  function toks(t) {
    return norm(t).split(/[\s-]+/).filter(function (w) { return w.length > 1 && STOP.indexOf(w) < 0; }).map(function (w) {
      if (EXACT[w]) return EXACT[w];
      for (var k in SYN) { if (w.indexOf(k) === 0) return SYN[k]; }
      return w.length > 4 ? w.replace(/(es|s|x)$/, "") : w;
    });
  }
  var DOCS = KB.map(function (e) { var m = {}; toks(e.k).forEach(function (w) { m[w] = 1; }); toks(e.t).forEach(function (w) { m[w] = 1.6; }); return m; });
  var DF = {}; DOCS.forEach(function (m) { for (var w in m) DF[w] = (DF[w] || 0) + 1; });
  function idf(w) { return Math.log(1 + KB.length / (DF[w] || 0.5)); }
  function prefixHit(m, w) { if (m[w]) return m[w]; if (w.length < 5) return 0; for (var k in m) { if (k.length > 4 && k.indexOf(w.slice(0, 5)) === 0) return 0.6; } return 0; }
  var PRODS = (D.products || []).map(function (p) { return p.slug; });
  var ASPECT = { compo: ["composition", "ingredient", "contient", "allergene", "lactose", "gelatine", "mg", "dosage", "vegan"],
    prec: ["precaution", "anticoagulant", "interaction", "compatible", "pilule", "contraception", "enceinte", "allaitement", "grossesse", "traitement", "medicament", "danger", "risque", "contre", "secondaire", "enfant", "deconseille"],
    usage: ["prendre", "prise", "dose", "posologie", "quand", "moment", "matin", "soir", "duree", "gelule"],
    achat: ["prix", "acheter", "commander", "chf", "trouver", "pharmacie", "disponible"] };
  // toute question qui relie une plante à un effet ou un besoin de santé reçoit la réponse « santé »
  var HEALTH = ["sante", "maladie", "medecin", "diagnostic", "douleur", "diabete", "tension", "hypertension", "cancer", "soigner", "guerir", "symptome", "stress", "anxiete", "sommeil", "fatigue", "energie", "concentration", "memoire", "libido", "fertilite", "menopause", "regles", "hormone", "immunite", "digestion", "articulation", "inflammation", "maigrir", "poids", "muscle", "testosterone", "effet", "bienfait", "vertu", "efficace", "resultat", "aide", "aider", "calme", "detente", "vitalite", "forme", "depression", "burn"];
  var GREET = ["bonjour", "salut", "hello", "bonsoir", "coucou", "hey", "merci"];
  function answer(q) {
    var raw = norm(q).split(/\s+/).filter(Boolean);
    if (raw.length && raw.length <= 4 && raw.every(function (w) { return GREET.indexOf(w) >= 0 || STOP.indexOf(w) >= 0 || w.length < 3; })) return KB.filter(function (e) { return e.id === "hello"; });
    var qt = toks(q); if (!qt.length) return null;
    var health = KB.filter(function (e) { return e.id === "sante"; })[0];
    var isHealth = qt.some(function (w) { return HEALTH.indexOf(w) >= 0; });
    var prod = PRODS.filter(function (s) { return qt.indexOf(s) >= 0; })[0];
    if (prod) {
      var asp = null;
      for (var a in ASPECT) { if (qt.some(function (w) { return ASPECT[a].indexOf(w) >= 0; })) { asp = a; break; } }
      if (isHealth && asp !== "prec" && asp !== "compo") return [health, KB.filter(function (e) { return e.p === prod && e.x === "info"; })[0]];
      var hit = KB.filter(function (e) { return e.p === prod && e.x === (asp || "info"); })[0];
      if (hit) return [hit];
    }
    if (isHealth && health && !qt.some(function (w) { return ["enceinte", "allaitement", "grossesse"].indexOf(w) >= 0; })) return [health];
    if (!prod && qt.some(function (w) { return ["prix", "acheter", "commander", "paiement", "livraison", "twint", "boutique", "panier"].indexOf(w) >= 0; })) { var ach = KB.filter(function (e) { return e.id === "achat"; }); if (ach.length) return ach; }
    var wantsStore = qt.some(function (w) { return ["pharmacie", "droguerie", "point", "vente", "pres", "proche", "trouver", "magasin", "acheter"].indexOf(w) >= 0; });
    var nq = norm(q), places = [];
    STORES.forEach(function (s) {
      var addr = norm(s[1]).trim(), m = addr.match(/\b(\d{4})\s+([a-z\s'-]+)$/), city = m ? m[2].trim() : "", npa = m ? m[1] : "";
      var wb = function (t) { return new RegExp("(^|\\s)" + t.replace(/[-']/g, " ").trim() + "(\\s|$)").test(nq.replace(/[-']/g, " ")); };
      if ((city && city.length > 2 && wb(city)) || (npa && wb(npa)) || wb(norm(s[2]))) places.push(s);
    });
    if (places.length) return [{ store: places, t: "Points de vente" }];
    var qmax = qt.reduce(function (t, w) { return t + idf(w); }, 0);
    var scored = KB.map(function (e, i) {
      var sc = 0, cov = 0; qt.forEach(function (w) { var h = prefixHit(DOCS[i], w); if (h) { sc += h * idf(w); cov += idf(w); } });
      if (prod && e.p === prod) sc += 2;
      return { e: e, sc: sc, cov: qmax ? cov / qmax : 0 };
    }).sort(function (x, y) { return y.sc - x.sc; });
    var top = scored[0];
    if (wantsStore && (!top || top.cov < 0.6)) return [{ store: [], t: "Points de vente" }];
    if (!top || top.sc < 1.2 || top.cov < 0.55) return null;
    var res = [top.e];
    if (scored[1] && scored[1].sc > top.sc * 0.85 && scored[1].cov >= 0.55 && scored[1].e.p !== top.e.p) res.push(scored[1].e);
    return res;
  }
  function linkTo(u) { return /^(https?:|tel:|mailto:)/.test(u) ? u : BASE + u; }
  function mailUrl(topic, q) { return BASE + "contact.html?sujet=" + encodeURIComponent(topic || "Question sur un produit") + (q ? "&msg=" + encodeURIComponent(q) : "") + "#formulaire"; }
  function bubble(cls, h) { var d = document.createElement("div"); d.className = cls; d.innerHTML = h; body.appendChild(d); return d; }
  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function scrollB() { setTimeout(function () { body.scrollTop = body.scrollHeight; }, 30); }
  function chips(list) { var o = document.createElement("div"); o.className = "ast__chips"; list.forEach(function (t) { var b = document.createElement("button"); b.type = "button"; b.textContent = t; b.addEventListener("click", function () { ask(t); }); o.appendChild(b); }); body.appendChild(o); }
  function opts(list) { var o = document.createElement("div"); o.className = "ast__opts"; o.innerHTML = list; body.appendChild(o); }
  function reply(q) {
    var res = answer(q), mail = $("[data-ast-mail]", ast);
    if (!res) {
      bubble("ast__msg", "Je n'ai pas trouvé de réponse précise dans nos contenus. L'équipe VK Swiss vous répond personnellement : appelez-nous ou envoyez votre question, elle est déjà pré-remplie.");
      opts('<a href="' + mailUrl("Question sur un produit", q) + '"><span>Envoyer ma question par e-mail</span><span aria-hidden="true">→</span></a><a href="tel:' + TEL + '"><span>Appeler le ' + TEL_TXT + '</span><span aria-hidden="true">›</span></a>');
      if (mail) mail.href = mailUrl("Question sur un produit", q); scrollB(); return;
    }
    res.forEach(function (e) {
      if (!e) return;
      if (e.store) {
        if (!e.store.length) bubble("ast__msg", "Indiquez-moi votre ville ou votre NPA (par ex. « pharmacie à Sion » ou « 2900 ») et je vous donne les points de vente les plus proches. Plus de 120 pharmacies et drogueries proposent VK Swiss en Suisse.");
        else bubble("ast__msg", "<strong>" + e.store.length + " point" + (e.store.length > 1 ? "s" : "") + " de vente :</strong><ul class=\"ast__list\">" + e.store.slice(0, 6).map(function (s) { return "<li><strong>" + esc(s[0]) + "</strong><br>" + esc(s[1]) + "</li>"; }).join("") + "</ul>");
        opts('<a href="' + BASE + 'points-de-vente.html"><span>Voir tous les points de vente</span><span aria-hidden="true">→</span></a>');
        if (mail) mail.href = mailUrl("Point de vente", q); return;
      }
      bubble("ast__msg", e.a);
      if (e.l && e.l.length) opts(e.l.map(function (l) { return '<a href="' + linkTo(l[1]) + '"><span>' + esc(l[0]) + '</span><span aria-hidden="true">→</span></a>'; }).join(""));
      if (mail) mail.href = mailUrl(e.topic, q);
    });
    bubble("ast__hint", "Une autre question ? Écrivez-la ci-dessous, ou contactez-nous directement.");
    scrollB();
  }
  function ask(q) {
    q = (q || "").trim(); if (!q || !body) return;
    $$(".ast__chips", body).forEach(function (c) { c.remove(); });
    var y = document.createElement("p"); y.className = "ast__you"; y.textContent = q; body.appendChild(y);
    var typing = bubble("ast__typing", "<i></i><i></i><i></i>"); typing.setAttribute("aria-label", "Le conseiller écrit"); scrollB();
    setTimeout(function () { typing.remove(); reply(q); }, 450 + Math.min(700, q.length * 12));
  }
  function start() {
    if (started || !body) return; started = true;
    bubble("ast__msg", "Bonjour, je suis le <strong>conseiller VK Swiss</strong>. Je réponds à partir des contenus du site : plantes, compositions, ghee, précautions d'emploi, points de vente. Je ne donne pas d'avis médical.");
    chips(D.suggest || []);
  }
  function openAst() { if (!ast) return; sheetOpen(false); ast.classList.add("is-open"); ast.removeAttribute("inert"); ast.setAttribute("aria-hidden", "false"); start(); $$("[data-ast-open]").forEach(function (b) { b.setAttribute("aria-expanded", "true"); }); var i = $("#ast-q"); if (i && matchMedia("(min-width: 861px)").matches) i.focus(); }
  function closeAst() { if (!ast) return; ast.classList.remove("is-open"); ast.setAttribute("inert", ""); ast.setAttribute("aria-hidden", "true"); $$("[data-ast-open]").forEach(function (b) { b.setAttribute("aria-expanded", "false"); }); }
  form && form.addEventListener("submit", function (e) { e.preventDefault(); var i = $("#ast-q"); ask(i.value); i.value = ""; });
  $$("[data-ast-open]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); ast && ast.classList.contains("is-open") ? closeAst() : openAst(); }); });
  $$("[data-ast-close]").forEach(function (b) { b.addEventListener("click", closeAst); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { closeAst(); sheetOpen(false); } });
  if (location.hash === "#conseiller") openAst();
  window.VKask = function (q) { openAst(); ask(q); };

  if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register(BASE + "sw.js").catch(function () {});
})();
