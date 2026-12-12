# -*- coding: utf-8 -*-
"""Générateur statique du site vitrine VK Swiss (maquette HTML avant reconstruction WordPress/Elementor Pro).
Version 2 : sans e-commerce, sans allégation de santé, storytelling 3D au scroll (Runway + Blender)."""
import json, os, html
from data import SITE, PRODUCTS, FAQ, STORES, UNIVERSES, MANDATORY, ALLERGENS
import kb

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
U = SITE["url"]
TODAY = "2026-12-12"
for p in PRODUCTS:
    p["img"] = "assets/img/pack-%s.jpg" % p["slug"]
    p["url"] = "produits/%s.html" % p["slug"]
    p["uni"] = UNIVERSES[p["slug"]]

def e(s): return html.escape(s, quote=True)

ICONS = {
 "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
 "home": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/></svg>',
 "grid": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 "close": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 005 5L15 12l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/></svg>',
 "mountain": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 20l7-12 4 6 3-4 6 10z"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l8-8"/></svg>',
 "drop": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3s6 7 6 11a6 6 0 01-12 0c0-4 6-11 6-11z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
 "pause": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6v12M15 6v12"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>',
}

NAV = [("collection.html","La collection","collection"),("maison.html","La Maison","maison"),("ayurveda.html","Ayurvéda & ghee","ayurveda"),("points-de-vente.html","Où trouver VK Swiss","pdv"),("contact.html","Contact","contact")]
NOTICE = "Compléments alimentaires. Ils ne remplacent pas une alimentation variée et équilibrée ni un mode de vie sain. Ne pas dépasser la dose journalière recommandée. Tenir hors de portée des jeunes enfants."

# ---------------- Gabarit ----------------
def head(title, desc, path, depth, ld, og_img="assets/img/hero-alpes.jpg", extra="", tone=""):
    b = "../" * depth
    canon = U + "/" + (path if path != "index.html" else "")
    robots = '<meta name="robots" content="noindex, nofollow">' if os.environ.get('STAGING','1')=='1' else '<meta name="robots" content="index, follow, max-image-preview:large">'
    ldj = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return f'''<!DOCTYPE html>
<html lang="fr-CH" data-base="{b}"{f' data-tone="{tone}"' if tone else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="claude:search" content="Site vitrine VK Swiss : compléments alimentaires suisses associant plantes ayurvédiques et ghee. Récit défilant en 3D par univers (forêt, roche, lac, rose des Alpes, soleil, ambre), laboratoire vert, points de vente en pharmacie et conseiller en ligne.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{robots}
<meta property="og:type" content="website"><meta property="og:site_name" content="VK Swiss">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{U}/{og_img}"><meta property="og:locale" content="fr_CH">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f0f0f">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="VK Swiss">
<link rel="manifest" href="{b}manifest.webmanifest">
<link rel="icon" href="{b}assets/img/icon-192.png"><link rel="apple-touch-icon" href="{b}assets/img/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{b}assets/css/style.css">
{extra}{ldj}
</head>'''

def header(depth, cur, over=True):
    b = "../" * depth
    nav = "".join(f'<a href="{b}{h}"{" aria-current=\"page\"" if k==cur else ""}>{t}</a>' for h,t,k in NAV)
    logo = f'<a class="logo" href="{b}index.html" aria-label="VK Swiss, accueil"><img src="{b}assets/img/logo.png" alt="VK Swiss" width="56" height="54"></a>'
    tabs = [("index.html","Accueil","home","home"),("collection.html","Collection","grid","collection"),(None,"Conseil","chat","ast"),("points-de-vente.html","Trouver","pin","pdv"),("#menu","Menu","menu","menu")]
    tb = ""
    for h,t,i,k in tabs:
        if h is None:
            tb += f'<button type="button" data-ast-open aria-controls="ast" aria-expanded="false">{ICONS[i]}<span>{t}</span></button>'
        elif k == "menu":
            tb += f'<button type="button" data-sheet-open aria-controls="sheet" aria-expanded="false">{ICONS[i]}<span>{t}</span></button>'
        else:
            tb += f'<a href="{b}{h}"{" aria-current=\"page\"" if k==cur else ""}>{ICONS[i]}<span>{t}</span></a>'
    sheet_links = [("maison.html","La Maison","Le ghee, de l'alpage à la gélule"),("ayurveda.html","Ayurvéda & ghee","Le guide"),("index.html#film","Le film","55 secondes"),("faq.html","Questions fréquentes",""),("contact.html","Contact",SITE['tel']),("informations-reglementaires.html","Informations réglementaires","Compositions, précautions, mentions"),("mentions-legales.html","Mentions légales",""),("confidentialite.html","Confidentialité","")]
    sl = "".join(f'<a href="{b}{h}"><span>{t}</span><small>{s}</small></a>' for h,t,s in sheet_links)
    unis = "".join(f'<a class="sheet__uni" href="{b}{p["url"]}" style="--c:{p["color"]}"><i></i>{p["name"]}</a>' for p in PRODUCTS)
    return f'''<body>
<a class="skip" href="#main">Aller au contenu</a>
<div class="util"><div class="wrap"><div class="util__l"><span><span class="swiss" aria-hidden="true"></span>&nbsp; Fabriqué en Suisse</span><span>Compléments alimentaires · en pharmacie et droguerie</span></div><div class="util__r"><a href="tel:{SITE['tel_href']}">{SITE['tel']}</a><a href="{b}contact.html">Contact</a><a href="{b}informations-reglementaires.html">Informations réglementaires</a><span>Suisse · FR</span></div></div></div>
<header class="hdr{' hdr--over' if over else ''}">
 <div class="hdr__top"><div class="hdr__search"><a class="ico" href="{b}collection.html" aria-label="Voir la collection">{ICONS['search']}</a></div>{logo}
 <div class="hdr__icons"><button class="ico" type="button" data-ast-open aria-controls="ast" aria-expanded="false" aria-label="Ouvrir le conseiller VK Swiss">{ICONS['chat']}</button><a class="ico" href="{b}points-de-vente.html" aria-label="Où trouver VK Swiss">{ICONS['pin']}</a></div></div>
 <nav class="nav" aria-label="Navigation principale">{nav}</nav>
</header>
<div class="m-top{' m-top--over' if over else ''}"><button class="ico" type="button" data-ast-open aria-controls="ast" aria-label="Conseiller">{ICONS['chat']}</button>{logo}<a class="ico" href="{b}points-de-vente.html" aria-label="Où trouver VK Swiss">{ICONS['pin']}</a></div>
<nav class="tabbar" aria-label="Navigation de l'application">{tb}</nav>
<div class="sheet" id="sheet" aria-hidden="true" inert role="dialog" aria-modal="true" aria-label="Menu">
 <div class="sheet__bg" data-sheet-close></div>
 <div class="sheet__panel"><span class="sheet__grip" aria-hidden="true"></span><p class="eyebrow">Les six univers</p><div class="sheet__unis">{unis}</div><nav class="sheet__nav">{sl}</nav><button class="ico sheet__x" type="button" data-sheet-close aria-label="Fermer le menu">{ICONS['close']}</button></div>
</div>
'''

def footer(depth):
    b = "../" * depth
    prods = "".join(f'<li><a href="{b}{p["url"]}">{p["name"]}</a></li>' for p in PRODUCTS)
    return f'''<footer class="ftr">
 <div class="wrap">
  <div class="ftr__news"><div><p class="eyebrow" style="color:#9a9a9a">La lettre de la Maison</p><p class="h3" style="color:#fff;margin-top:10px">Nouveaux univers, nouvelles plantes, coulisses de l'alpage.</p></div>
   <form data-demo novalidate><label class="sr" for="nl">Votre adresse e-mail</label><input id="nl" type="email" required autocomplete="email" placeholder="Votre adresse e-mail"><button type="submit">S'inscrire</button><p data-ok hidden tabindex="-1" style="margin:10px 0 0">Merci ! Vous recevrez un e-mail de confirmation.</p></form></div>
  <div class="ftr__cols">
   <div><a class="logo" href="{b}index.html" style="align-items:flex-start"><img src="{b}assets/img/logo.png" alt="VK Swiss" width="64" height="61" style="filter:invert(1);height:61px" loading="lazy"></a><p style="margin-top:20px;max-width:300px">Une Maison suisse qui unit le ghee issu de lait suisse aux plantes de la tradition ayurvédique.</p><p>Distribution : {SITE['distrib']}</p><p><a href="tel:{SITE['tel_href']}">{SITE['tel']}</a><br><a href="mailto:{SITE['email']}">{SITE['email']}</a></p></div>
   <div><h4>Les univers</h4><ul>{prods}</ul></div>
   <div><h4>La Maison</h4><ul><li><a href="{b}maison.html">Notre histoire</a></li><li><a href="{b}ayurveda.html">Ayurvéda & ghee</a></li><li><a href="{b}index.html#film">Le film</a></li><li><a href="{b}points-de-vente.html">Où trouver VK Swiss</a></li><li><a href="{b}contact.html?sujet=Demande%20revendeur#formulaire">Devenir revendeur</a></li></ul></div>
   <div><h4>Informations</h4><ul><li><a href="{b}faq.html">Questions fréquentes</a></li><li><a href="{b}informations-reglementaires.html">Informations réglementaires</a></li><li><a href="{b}contact.html">Contact</a></li><li><a href="https://www.instagram.com/vk___swiss/" rel="noopener">Instagram</a> · <a href="https://www.tiktok.com/@vkswiss" rel="noopener">TikTok</a></li></ul></div>
  </div>
  <div class="ftr__legal"><p>{NOTICE} Les informations de ce site ne constituent pas un avis médical.</p><p><a href="{b}mentions-legales.html">Mentions légales</a> · <a href="{b}confidentialite.html">Confidentialité (nLPD / RGPD)</a> · <a href="{b}informations-reglementaires.html">Informations réglementaires</a> · © 2026 VK Swiss</p></div>
 </div>
</footer>
<section class="ast" id="ast" aria-hidden="true" inert aria-label="Conseiller VK Swiss">
 <div class="ast__head"><span class="swiss" aria-hidden="true" style="width:30px;height:30px"></span><div><strong>Conseiller VK Swiss</strong><small>Répond à partir des contenus du site · ne donne pas d'avis médical</small></div><button class="ico" type="button" data-ast-close aria-label="Fermer le conseiller">{ICONS['close']}</button></div>
 <div class="ast__body" aria-live="polite"></div>
 <form class="ast__form" data-ast-form autocomplete="off"><label class="sr" for="ast-q">Votre question</label><input id="ast-q" name="q" type="text" maxlength="200" placeholder="Posez votre question…" enterkeyhint="send"><button type="submit" aria-label="Envoyer la question">{ICONS['arrow']}</button></form>
 <div class="ast__cta"><a class="btn btn--ghost" href="tel:{SITE['tel_href']}">Appeler</a><a class="btn btn--red" data-ast-mail href="{b}contact.html#formulaire">Écrire</a></div>
</section>
<button class="ast-fab" type="button" data-ast-open aria-controls="ast" aria-expanded="false"><i aria-hidden="true"></i>Une question&nbsp;?</button>
<script src="{b}assets/js/data.js"></script>
<script src="{b}assets/js/app.js" defer></script>
</body></html>'''

ORG = {"@context":"https://schema.org","@type":"Organization","@id":U+"/#org","name":"VK Swiss","url":U,"logo":U+"/assets/img/logo.png","email":SITE["email"],"telephone":SITE["tel"],
       "address":{"@type":"PostalAddress","streetAddress":"Case postale 27","postalCode":"2854","addressLocality":"Bassecourt","addressRegion":"JU","addressCountry":"CH"},
       "sameAs":["https://www.instagram.com/vk___swiss/","https://www.tiktok.com/@vkswiss"],
       "description":"Maison suisse de compléments alimentaires associant le ghee issu de lait suisse à des plantes de la tradition ayurvédique."}
def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":U+"/"+h} for i,(n,h) in enumerate(items)]}

def write(path, s):
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(s)

# ---------------- Storytelling 3D au scroll ----------------
FRAMES = 72
OBJN = json.load(open(os.path.join(OUT,"assets/3d/frames.json"))) if os.path.exists(os.path.join(OUT,"assets/3d/frames.json")) else {}
def story(key, chapters, depth, obj=None, finale="", height=520, label="", labs=(), framesto=0.5):
    """chapters : liste de (eyebrow, titre, texte). obj : slug d'une séquence Blender (coffret 3D)."""
    b = "../" * depth
    u = UNIVERSES[key]
    n = len(chapters)
    chs = ""
    for i, (eb, t, txt) in enumerate(chapters):
        a, z = i / n, (i + 1) / n
        tag = "h1" if i == 0 else "h2"
        side = ["l", "r", "c", "l"][i % 4] if key not in ("accueil",) else ["c", "l", "r", "c"][i % 4]
        chs += f'<div class="ch ch--{side}" data-from="{a:.3f}" data-to="{z:.3f}"><p class="eyebrow">{e(eb)}</p><{tag} class="ch__t">{e(t)}</{tag}><p class="ch__p">{e(txt)}</p></div>'
    objc = f'<canvas class="story__obj" data-obj="{b}assets/3d/{obj}/" data-objframes="{OBJN.get(obj,24)}" data-objfrom="0.72" data-objto="0.99" aria-hidden="true"></canvas>' if obj else ""
    labc = "".join(f'<img class="story__lab" src="{b}assets/lab/{src}.jpg" data-from="{a}" data-to="{z}" alt="" aria-hidden="true" loading="lazy" decoding="async">' for src, a, z in labs)
    poster = f"{b}assets/story/{key}/poster.jpg"
    return f'''<section class="story story--{u['tone']}" data-story="{b}assets/story/{key}/" data-framesto="{framesto}" data-fx="{u['fx']}" style="--sh:{height}svh" aria-label="{e(label or u['name'])}">
 <div class="story__stage">
  <img class="story__poster" src="{poster}" alt="" aria-hidden="true" fetchpriority="high">
  <canvas class="story__cv" aria-hidden="true"></canvas>
  {labc}
  <canvas class="story__fx" aria-hidden="true"></canvas>
  <div class="story__veil" aria-hidden="true"></div>
  {objc}{finale}
  <div class="story__chs">{chs}</div>
  <div class="story__meta"><span>{e(u['name'])}</span><span class="story__prog" aria-hidden="true"><i></i></span><span>{e(u['place'])}</span></div>
  <p class="story__hint" aria-hidden="true">Faites défiler</p>
 </div>
</section>'''

def uni_card(p, depth, big=False):
    b = "../" * depth
    return f'''<a class="uni rv{' uni--big' if big else ''}" href="{b}{p['url']}" style="--c:{p['color']}">
 <span class="uni__bg"><img src="{b}assets/story/{p['slug']}/poster.jpg" alt="" loading="lazy" width="800" height="800"></span>
 <span class="uni__box"><img src="{b}assets/3d/{p['slug']}/final.webp" alt="Coffret VK Swiss {e(p['name'])} et son blister de gélules" loading="lazy" width="800" height="600"></span>
 <span class="uni__txt"><span class="eyebrow">Univers · {e(p['uni']['name'])}</span><strong>{p['name']}</strong><span class="uni__lat">{e(p['latin'])}</span><span class="uni__go">Entrer dans l'univers {ICONS['arrow']}</span></span>
</a>'''

def where_block(depth, dark=False):
    b = "../" * depth
    return f'''<section class="sec{' sec--ink' if dark else ' sec--stone'}"><div class="wrap split">
 <div class="split__body rv"><p class="eyebrow">En pharmacie et droguerie</p><h2 class="h2">Plus de 120 points de vente en Suisse.</h2><p>De Porrentruy à Genève, de Verbier à Zurich : VK Swiss est disponible chez des pharmaciens et droguistes, qui sauront vous conseiller selon votre situation.</p>
 <div class="btns"><a class="btn{' btn--light' if dark else ''}" href="{b}points-de-vente.html">Trouver un point de vente</a><button class="btn btn--ghost{' btn--ghost-l' if dark else ''}" type="button" data-ast-open aria-controls="ast">Poser une question</button></div></div>
 <div class="split__media rv" style="aspect-ratio:1/1"><img src="{b}assets/img/rituel.jpg" alt="Main tenant une gélule dorée près d'un verre d'eau, lumière du matin" loading="lazy" width="1024" height="1024"></div>
</div></section>'''

# ---------------- Accueil ----------------
def page_home():
    ld = [ORG, {"@context":"https://schema.org","@type":"WebSite","name":"VK Swiss","url":U,"inLanguage":"fr-CH"},
          {"@context":"https://schema.org","@type":"VideoObject","name":"VK Swiss — L'or des Alpes, la sagesse de l'ayurvéda","description":"Film de marque VK Swiss : le ghee issu de lait suisse et six plantes de la tradition ayurvédique, une gélule par jour, fabriqué en Suisse.","thumbnailUrl":U+"/assets/img/pub-poster.jpg","contentUrl":U+"/assets/video/pub.mp4","uploadDate":"2026-11-24","duration":"PT55S","inLanguage":"fr-CH"},
          {"@context":"https://schema.org","@type":"ItemList","name":"Collection VK Swiss","itemListElement":[{"@type":"ListItem","position":i+1,"url":U+"/"+p["url"],"name":p["full"]} for i,p in enumerate(PRODUCTS)]}]
    boxes = "".join(f'<img class="fin__box" style="--i:{i}" src="assets/3d/{p["slug"]}/final.webp" alt="" width="800" height="600" loading="lazy">' for i,p in enumerate(PRODUCTS))
    finale = f'<div class="fin" data-from="0.78" aria-hidden="true">{boxes}</div>'
    chapters = [
      ("Maison suisse · Ayurvéda", "L'or des Alpes, la sagesse de l'ayurvéda.", "Tout commence très haut, au-dessus de la mer de nuages, quand le soleil touche les glaciers."),
      ("Le ghee", "Né du lait des alpages.", "Le lait des alpages suisses devient beurre, puis il est clarifié lentement : c'est le ghee, une matière grasse pure et dorée."),
      ("Au laboratoire", "Six plantes, encapsulées en Suisse.", "Ashwagandha, shilajit, bacopa, shatavari, tribulus, curcuma : dans un laboratoire suisse, chaque plante rejoint le ghee dans une capsule."),
      ("La collection", "Six univers. Une gélule par jour.", "Chaque formule a son paysage. Faites défiler, puis entrez dans celui de votre choix."),
    ]
    s = head("VK Swiss | Plantes ayurvédiques et ghee suisse — Compléments alimentaires fabriqués en Suisse",
             "VK Swiss unit six plantes de la tradition ayurvédique (ashwagandha, shilajit, bacopa, shatavari, tribulus, curcuma) au ghee issu de lait suisse. Compléments alimentaires fabriqués en Suisse, en pharmacie et droguerie.",
             "index.html", 0, ld, extra='<link rel="preload" as="image" href="assets/story/accueil/poster.jpg">\n', tone="dawn")
    s += header(0, "home")
    s += '<main id="main">' + story("accueil", chapters, 0, finale=finale, height=600, labs=(("ghee",0.21,0.53),("usine",0.47,1.0)), framesto=0.3, label="L'histoire VK Swiss, des cimes à la gélule")
    s += f'''<section class="sec" id="collection"><div class="wrap">
 <div class="sec__head rv"><p class="eyebrow">La collection</p><h2 class="h2">Six plantes, six univers, un seul ghee.</h2><p class="lead">Chaque gélule réunit une plante de la tradition ayurvédique et un ghee issu de lait suisse. Chaque plante a son paysage suisse : une forêt, une roche, un lac, un versant fleuri, une terrasse au soleil, une cuisine de chalet.</p></div>
 <div class="unis">{''.join(uni_card(p,0) for p in PRODUCTS)}</div>
</div></section>
<section class="sec sec--ink film" id="film" aria-labelledby="film-t"><div class="wrap">
 <div class="sec__head rv"><p class="eyebrow">Le film</p><h2 class="h2" id="film-t">L'or des Alpes, la sagesse de l'ayurvéda.</h2><p class="lead" style="color:#d7d7d7">Une minute pour découvrir la Maison VK Swiss, son ghee suisse et ses six formules.</p></div>
 <div class="film__frame rv">
  <video id="pub" preload="none" playsinline controls poster="assets/img/pub-poster.jpg" aria-describedby="film-transcript">
   <source src="assets/video/pub-720.mp4" type="video/mp4" media="(max-width: 860px)"><source src="assets/video/pub.mp4" type="video/mp4">
  </video>
  <script type="text/vtt" id="pub-vtt">
WEBVTT

00:00:04.500 --> 00:00:11.200
Au cœur des Alpes suisses, le lait des alpages donne naissance à un or pur : le ghee.

00:00:13.500 --> 00:00:22.300
Depuis des millénaires, l'ayurvéda l'associe aux plantes les plus précieuses. Ashwagandha. Curcuma. Shilajit.

00:00:27.500 --> 00:00:35.600
VK Swiss réunit ces deux mondes, en six formules d'exception. Une seule gélule par jour. Fabriquée en Suisse.

00:00:42.500 --> 00:00:53.700
Commencez votre rituel dès aujourd'hui, en pharmacie ou sur vk-swiss.ch. VK Swiss. L'or des Alpes, la sagesse de l'ayurvéda.
  </script>
  <button class="film__play" type="button" data-film-play aria-label="Lire le film VK Swiss avec le son"><span aria-hidden="true"></span>Regarder le film · 55 s</button>
 </div>
 <div class="film__cta rv"><a class="btn btn--light" href="collection.html">Découvrir la collection</a><a class="btn btn--ghost btn--ghost-l" href="points-de-vente.html">Trouver un point de vente</a></div>
 <details class="film__tr" id="film-transcript"><summary>Transcription du film</summary><p>Au cœur des Alpes suisses, le lait des alpages donne naissance à un or pur : le ghee. Depuis des millénaires, l'ayurvéda l'associe aux plantes les plus précieuses. Ashwagandha. Curcuma. Shilajit. VK Swiss réunit ces deux mondes, en six formules d'exception. Une seule gélule par jour. Fabriquée en Suisse. Commencez votre rituel dès aujourd'hui, en pharmacie ou sur vk-swiss.ch. VK Swiss. L'or des Alpes, la sagesse de l'ayurvéda.</p></details>
</div></section>
<section class="sec"><div class="wrap split">
 <div class="split__media rv"><img src="assets/img/ghee.jpg" alt="Goutte de ghee doré tombant d'une cuillère dans un bol de porcelaine" loading="lazy" width="1024" height="1280"></div>
 <div class="split__body rv"><p class="eyebrow">Le secret de la Maison</p><h2 class="h2">Le ghee, au cœur de chaque gélule.</h2>
 <p>Dans la tradition ayurvédique, une plante est très rarement préparée seule : elle est presque toujours associée à une matière grasse noble, le ghee. VK Swiss a fait de cette association traditionnelle sa signature, avec un ghee issu de lait suisse.</p>
 <a class="link" href="maison.html">De l'alpage à la gélule</a></div>
</div></section>
<section class="sec sec--ink"><div class="wrap"><div class="pillars">
 <div class="pillar rv">{ICONS['mountain']}<h3>Fabriqué en Suisse</h3><p>Ghee issu de lait suisse, fabrication en Suisse.</p></div>
 <div class="pillar rv">{ICONS['leaf']}<h3>Six plantes choisies</h3><p>Extraits standardisés lorsque c'est pertinent.</p></div>
 <div class="pillar rv">{ICONS['drop']}<h3>Une gélule par jour</h3><p>La plante et le ghee, réunis dans une capsule.</p></div>
 <div class="pillar rv">{ICONS['shield']}<h3>Transparence</h3><p>Compositions, allergènes et précautions publiés.</p><a class="link link--l" href="informations-reglementaires.html">Informations réglementaires</a></div>
</div></div></section>
{where_block(0)}
</main>'''
    s += footer(0)
    write("index.html", s)

# ---------------- Collection ----------------
def page_collection():
    ld = [ORG, crumbs_ld([("Accueil",""),("La collection","collection.html")]),
          {"@context":"https://schema.org","@type":"CollectionPage","name":"La collection VK Swiss","url":U+"/collection.html"}]
    rows = "".join(f'<tr><th scope="row"><a class="link" href="{p["url"]}">{p["name"]}</a></th><td><em>{e(p["latin"])}</em></td><td>{e(p["part"])}</td><td>{e(p["facts"][0][0])} : {e(p["facts"][0][1])}</td><td>{e(p["facts"][-1][1])}</td></tr>' for p in PRODUCTS)
    s = head("La collection | Six plantes ayurvédiques et ghee suisse — VK Swiss", "Ashwagandha KSM-66®, shilajit, bacopa, shatavari, tribulus, curcuma : les six formules VK Swiss associent une plante de la tradition ayurvédique au ghee issu de lait suisse. Compositions et univers.", "collection.html", 0, ld, tone="paper")
    s += header(0, "collection", over=False)
    s += f'''<main id="main"><section class="sec" style="padding-top:56px"><div class="wrap">
<div class="sec__head"><p class="crumbs"><a href="index.html">Accueil</a> / La collection</p><h1 class="h1" style="font-size:clamp(40px,5vw,68px)">La collection</h1><p class="lead">Six plantes de la tradition ayurvédique, une même signature : le ghee issu de lait suisse. Chacune a son univers : entrez-y.</p></div>
<div class="unis unis--page">{''.join(uni_card(p,0,big=True) for p in PRODUCTS)}</div>
</div></section>
<section class="sec sec--stone"><div class="wrap"><div class="sec__head rv"><p class="eyebrow">En un coup d'œil</p><h2 class="h2">Les six compositions</h2></div>
<div class="tbl"><table><thead><tr><th>Formule</th><th>Nom botanique</th><th>Partie utilisée</th><th>Ingrédient principal (par gélule)</th><th>Ghee</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">1 gélule par jour. Allergènes : {ALLERGENS}. Compositions complètes et précautions : <a class="link" href="informations-reglementaires.html">informations réglementaires</a>.</p></div></section>
{where_block(0, dark=True)}</main>'''
    s += footer(0)
    write("collection.html", s)

# ---------------- Produit ----------------
def page_product(p):
    others = [x for x in PRODUCTS if x["slug"] != p["slug"]]
    facts = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a,b in p["facts"])
    mand = "".join(f"<li>{e(x)}</li>" for x in MANDATORY)
    ld = [ORG, crumbs_ld([("Accueil",""),("La collection","collection.html"),(p["name"],p["url"])]),
          {"@context":"https://schema.org","@type":"Product","name":p["full"],"image":[U+"/"+p["img"], U+"/assets/3d/%s/final.webp" % p["slug"]],"description":p["short"],
           "sku":"VK-"+p["slug"].upper(),"brand":{"@type":"Brand","name":"VK Swiss"},"countryOfOrigin":"CH","category":"Complément alimentaire",
           "additionalProperty":[{"@type":"PropertyValue","name":"Plante","value":p["latin"]},{"@type":"PropertyValue","name":"Partie utilisée","value":p["part"]},{"@type":"PropertyValue","name":"Contenance","value":"30 gélules"},{"@type":"PropertyValue","name":"Dose journalière recommandée","value":"1 gélule"},{"@type":"PropertyValue","name":"Allergènes","value":"lait, poisson"}]}]
    s = head(f"{p['name']} & ghee suisse — l'univers {p['uni']['name'].lower()} | VK Swiss", f"{p['full']} : {p['short']} Complément alimentaire fabriqué en Suisse, en pharmacie et droguerie.", p["url"], 1, ld, og_img="assets/story/%s/poster.jpg" % p["slug"], tone=p["uni"]["tone"])
    s += header(1, "collection")
    s += f'<main id="main" style="--c:{p["color"]}">' + story(p["slug"], p["chapters"], 1, obj=p["slug"], height=560, labs=((p["slug"],0.46,0.80),), framesto=0.52, label=f"L'univers {p['name']}")
    s += f'''<section class="sec pinfo"><div class="wrap pinfo__grid">
 <div class="pinfo__media rv"><img src="../assets/3d/{p['slug']}/final.webp" alt="Coffret VK Swiss {e(p['name'])} et son blister de 6 gélules" width="800" height="600" loading="lazy"><img src="../{p['img']}" alt="Emballage VK Swiss {e(p['name'])}, ghee naturel suisse, complément alimentaire" width="1200" height="900" loading="lazy"></div>
 <div class="pinfo__body">
  <p class="crumbs"><a href="../index.html">Accueil</a> / <a href="../collection.html">La collection</a> / {p['name']}</p>
  <p class="eyebrow" style="display:flex;gap:10px;align-items:center"><span class="dot" style="background:{p['color']}"></span>Complément alimentaire · <em style="text-transform:none;letter-spacing:0;font-family:var(--sans);font-size:15px;color:var(--grey)">{e(p['latin'])}</em></p>
  <h2 class="h1" style="font-size:clamp(36px,4vw,56px)">{e(p['full'])}</h2>
  <p class="lead" style="margin:0">{e(p['tagline'])}</p>
  <p>{e(p['story'])}</p>
  <div class="tbl tbl--facts"><table><caption>Par gélule (dose journalière recommandée : 1 gélule)</caption><tbody>{facts}</tbody></table></div>
  <div class="btns"><a class="btn btn--red" href="../points-de-vente.html">Trouver en pharmacie</a><button class="btn btn--ghost" type="button" data-ast-open aria-controls="ast">Une question ?</button></div>
  <div class="acc">
   <details open><summary>Composition</summary><div class="acc__b">{e(p['ingredients'])}<br><strong>Allergènes : {ALLERGENS}.</strong> Ne convient pas aux régimes végétariens ou végétaliens.</div></details>
   <details><summary>Mode d'emploi</summary><div class="acc__b">1 gélule par jour, avec un verre d'eau. Ne pas dépasser la dose journalière recommandée. 30 gélules par pot.</div></details>
   <details><summary>Précautions d'emploi</summary><div class="acc__b">{e(p['precautions'])}{('<p class="note" style="margin-top:12px">' + e(p['note_fr']) + '</p>') if p['note_fr'] else ''}</div></details>
   <details><summary>Mentions obligatoires</summary><div class="acc__b"><ul class="points">{mand}</ul><p class="note">Origine de la plante : {e(p['origin'])}. Ghee issu de lait suisse. Fabriqué en Suisse pour AXES Sàrl, Bassecourt (JU). Numéro de lot et date de durabilité minimale : voir l'emballage.</p></div></details>
  </div>
 </div>
</div></section>
<section class="sec sec--stone"><div class="wrap"><div class="sec__head"><p class="eyebrow">Les autres univers</p><h2 class="h2">Continuer le voyage</h2></div><div class="unis unis--rail">{''.join(uni_card(x,1) for x in others)}</div></div></section>
<div class="sticky-cta"><span><span class="dot" style="background:{p['color']}"></span>{p['name']} · en pharmacie et droguerie</span><a class="btn btn--red" href="../points-de-vente.html">Trouver</a></div>
</main>'''
    s += footer(1)
    write(p["url"], s)

# ---------------- Maison ----------------
def page_maison():
    ld = [ORG, crumbs_ld([("Accueil",""),("La Maison","maison.html")]), {"@context":"https://schema.org","@type":"AboutPage","name":"La Maison VK Swiss","url":U+"/maison.html"}]
    chapters = [
      ("Univers · Le chalet", "Une idée née entre deux mondes.", "D'un côté la Suisse et son lait d'alpage. De l'autre, l'ayurvéda et ses plantes. VK Swiss est né de leur rencontre."),
      ("Le geste", "Le beurre, chauffé lentement.", "Dans le chaudron, l'eau s'évapore et les protéines du lait se séparent. Il ne reste qu'une matière grasse limpide."),
      ("Le ghee", "Une matière grasse pure et dorée.", "Le ghee a un parfum de noisette et se conserve longtemps. Dans l'ayurvéda, il accompagne les plantes depuis des siècles."),
      ("La Maison", "Fabriqué en Suisse, distribué depuis le Jura.", "Les gélules VK Swiss sont fabriquées en Suisse et distribuées par AXES Sàrl, à Bassecourt."),
    ]
    s = head("La Maison VK Swiss | Le ghee suisse et les plantes de l'ayurvéda", "L'histoire de VK Swiss : une Maison suisse qui associe le ghee issu de lait suisse aux plantes de la tradition ayurvédique. Fabriqué en Suisse, distribué depuis le Jura.", "maison.html", 0, ld, tone="amber")
    s += header(0, "maison")
    s += '<main id="main">' + story("maison", chapters, 0, height=520, labs=(("ghee",0.48,0.78),("usine",0.72,1.0)), framesto=0.54, label="La Maison VK Swiss")
    s += f'''<section class="sec"><div class="wrap"><p class="quote rv">« Nous n'avons rien inventé. Nous avons réuni ce que la Suisse et l'ayurvéda ont de plus précieux. »</p><p class="center eyebrow" style="margin-top:28px">La Maison VK Swiss</p></div></section>
<section class="sec sec--stone" id="ghee"><div class="wrap split"><div class="split__media rv"><img src="assets/img/ghee.jpg" alt="Ghee suisse doré" loading="lazy" width="1024" height="1280"></div>
<div class="split__body rv"><p class="eyebrow">Le ghee suisse</p><h2 class="h2">De l'alpage à la gélule.</h2><p>Le ghee est un beurre clarifié. On chauffe doucement le beurre pour en séparer l'eau et les protéines du lait, jusqu'à obtenir une matière grasse pure, dorée et stable.</p><p>Le ghee des gélules VK Swiss est issu de lait suisse. Selon la formule, chaque gélule en contient entre 420 et 510 mg.</p></div></div></section>
<section class="sec"><div class="wrap split split--rev"><div class="split__media rv"><img src="assets/img/ayurveda.jpg" alt="Plantes, racines et épices sur une table" loading="lazy" width="1024" height="1280"></div>
<div class="split__body rv"><p class="eyebrow">Les plantes</p><h2 class="h2">Six plantes, choisies avec soin.</h2><p>Ashwagandha KSM-66®, shilajit, bacopa, shatavari, tribulus et curcuma : six plantes de la tradition ayurvédique, sélectionnées dans leurs régions d'origine, sous forme d'extraits standardisés lorsque c'est pertinent (withanolides, bacosides, acide fulvique, saponines).</p><a class="link" href="collection.html">Découvrir les six univers</a></div></div></section>
<section class="sec sec--ink"><div class="wrap split"><div class="split__body rv"><p class="eyebrow">Une Maison jurassienne</p><h2 class="h2">Fabriqué en Suisse, conseillé en pharmacie.</h2><p>Les produits VK Swiss sont fabriqués en Suisse et distribués par AXES Sàrl, à Bassecourt, dans le Jura. Ils sont disponibles dans plus de 120 pharmacies et drogueries en Suisse.</p><a class="btn btn--light" href="points-de-vente.html">Nos points de vente</a></div><div class="split__media rv" style="aspect-ratio:4/3;background:#fff"><img src="assets/img/gamme.jpg" alt="Les six coffrets de la gamme VK Swiss" loading="lazy" width="1200" height="800" style="object-fit:contain"></div></div></section>
</main>'''
    s += footer(0)
    write("maison.html", s)

# ---------------- Ayurvéda (guide GEO) ----------------
def page_ayurveda():
    faqs = FAQ[:3]
    ld = [ORG, crumbs_ld([("Accueil",""),("Ayurvéda & ghee","ayurveda.html")]),
          {"@context":"https://schema.org","@type":"Article","headline":"Ayurvéda et ghee : le guide VK Swiss","author":{"@id":U+"/#org"},"publisher":{"@id":U+"/#org"},"inLanguage":"fr-CH","datePublished":"2026-11-24","dateModified":TODAY,"image":U+"/assets/story/ayurveda/poster.jpg","mainEntityOfPage":U+"/ayurveda.html"},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]
    chapters = [
      ("Univers · La serre", "Ayurvéda et ghee : le guide.", "Une serre de verre posée sur l'alpage, à l'aube. À l'intérieur, les six plantes de la collection."),
      ("L'ayurvéda", "« La science de la vie ».", "C'est le sens du mot sanskrit. Un système traditionnel né en Inde il y a plusieurs millénaires."),
      ("Le ghee", "Presque jamais une plante seule.", "Dans la tradition ayurvédique, les plantes sont très souvent préparées avec du ghee."),
      ("VK Swiss", "La plante et le ghee, réunis.", "Chaque gélule VK Swiss reprend cette association, avec un ghee issu de lait suisse."),
    ]
    rows = "".join(f'<tr><th scope="row"><a class="link" href="{p["url"]}">{p["name"]}</a></th><td><em>{e(p["latin"])}</em></td><td>{e(p["part"])}</td><td>{e(p["origin"])}</td><td>{e(p["uni"]["name"])}</td></tr>' for p in PRODUCTS)
    s = head("Ayurvéda et ghee : le guide | VK Swiss", "Qu'est-ce que l'ayurvéda ? Qu'est-ce que le ghee ? Pourquoi la tradition associe-t-elle plantes et ghee ? Que signifie « extrait standardisé » ? Le guide VK Swiss, sans jargon.", "ayurveda.html", 0, ld, tone="mist")
    s += header(0, "ayurveda")
    s += '<main id="main">' + story("ayurveda", chapters, 0, height=500, labs=(("usine",0.70,1.0),), framesto=0.76, label="La serre : le guide ayurvéda et ghee")
    s += f'''<article><section class="sec" style="padding-bottom:40px"><div class="wrap" style="max-width:860px"><p class="crumbs"><a href="index.html">Accueil</a> / Ayurvéda & ghee</p>
<p class="lead" style="margin-top:20px"><strong>En bref :</strong> le ghee est un beurre clarifié que la tradition ayurvédique associe très souvent aux plantes. VK Swiss reprend cette association : six plantes et un ghee issu de lait suisse, dans une gélule à prendre une fois par jour. Ce guide décrit une tradition ; il ne constitue pas un avis médical.</p></div></section>
<div class="wrap" style="max-width:860px;display:grid;gap:56px;padding-bottom:100px">
<section id="ayurveda"><h2 class="h2" style="margin-bottom:18px">Qu'est-ce que l'ayurvéda ?</h2><p>L'ayurvéda, littéralement « science de la vie » en sanskrit, est un système traditionnel né en Inde il y a plusieurs millénaires. Il accorde une grande place à l'alimentation, au rythme de vie et à l'usage des plantes. En Suisse comme dans l'Union européenne, les produits qui s'en inspirent et sont vendus comme compléments alimentaires restent des denrées alimentaires : ils ne sont pas des médicaments.</p></section>
<section id="ghee"><h2 class="h2" style="margin-bottom:18px">Qu'est-ce que le ghee ?</h2><p>Le ghee est un beurre clarifié. Chauffé lentement, le beurre perd son eau et ses protéines de lait ; il ne reste qu'une matière grasse pure, dorée, au goût de noisette, qui se conserve longtemps. C'est un produit laitier : il fait partie des allergènes (lait).</p></section>
<section id="pourquoi"><h2 class="h2" style="margin-bottom:18px">Pourquoi associer plantes et ghee ?</h2><p>Dans la tradition ayurvédique, une plante est rarement prise seule : elle est préparée ou consommée avec un support, et le ghee est le plus utilisé. La cuisine indienne associe d'ailleurs depuis toujours le curcuma, le poivre noir et une matière grasse. VK Swiss reprend cette association dans une gélule. C'est un choix de recette inspiré de la tradition, et non une promesse d'effet.</p></section>
<section id="plantes"><h2 class="h2" style="margin-bottom:18px">Les six plantes de la collection</h2><div class="tbl"><table><thead><tr><th>Plante</th><th>Nom botanique</th><th>Partie utilisée</th><th>Origine</th><th>Univers</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section id="extraits"><h2 class="h2" style="margin-bottom:18px">Que signifie « extrait standardisé » ?</h2><p>Un extrait standardisé garantit une teneur constante en composés caractéristiques de la plante, d'un lot à l'autre. L'ashwagandha VK Swiss utilise l'extrait KSM-66®, issu uniquement de racines et standardisé à 5 % de withanolides. Le bacopa est standardisé à 20 % de bacosides ; le shilajit apporte 170 mg d'acide fulvique par gélule et le tribulus 315 mg de saponines.</p></section>
<section id="choisir"><h2 class="h2" style="margin-bottom:18px">Comment choisir ?</h2><p>Nous ne recommandons pas une plante pour un besoin de santé : seul votre médecin ou votre pharmacien peut vous conseiller selon votre situation, vos traitements et vos antécédents. Lisez toujours les précautions d'emploi de chaque formule.</p><p><a class="link" href="informations-reglementaires.html">Précautions et mentions par produit</a></p></section>
<section id="faq"><h2 class="h2" style="margin-bottom:18px">Questions fréquentes</h2><div class="acc">{''.join(f'<details><summary>{e(q)}</summary><div class="acc__b">{e(a)}</div></details>' for q,a in faqs)}</div><p style="margin-top:20px"><a class="link" href="faq.html">Toutes les questions</a></p></section>
<p class="note">Les informations de cette page décrivent une tradition et la composition des produits. Elles ne constituent pas un avis médical. {NOTICE}</p>
</div></article></main>'''
    s += footer(0)
    write("ayurveda.html", s)

# ---------------- Points de vente ----------------
def page_pdv():
    n = sum(len(v) for v in STORES.values())
    opts = "".join(f'<option value="{e(c)}">{e(c)} ({len(v)})</option>' for c,v in STORES.items())
    cards = ""
    for c, lst in STORES.items():
        cards += f'<p class="canton" data-canton-title="{e(c)}">{e(c)}</p>'
        for name, addr in lst:
            q = html.escape("https://www.google.com/maps/search/?api=1&query=" + (name + ", " + addr).replace(" ", "+"))
            cards += f'<div class="store" data-store data-canton="{e(c)}"><h3>{e(name)}</h3><p>{e(addr)}</p><a href="{q}" target="_blank" rel="noopener">Itinéraire</a></div>'
    ld = [ORG, crumbs_ld([("Accueil",""),("Où trouver VK Swiss","points-de-vente.html")]),
          {"@context":"https://schema.org","@type":"ItemList","name":"Pharmacies et drogueries proposant VK Swiss en Suisse","numberOfItems":n,
           "itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Pharmacy","name":nm,"address":ad}} for i,(nm,ad) in enumerate([x for v in STORES.values() for x in v])]}]
    s = head("Où trouver VK Swiss | Pharmacies et drogueries en Suisse", f"Trouvez VK Swiss près de chez vous : {n} pharmacies et drogueries en Suisse (Jura, Genève, Vaud, Valais, Berne, Neuchâtel, Fribourg, Tessin, Zurich…).", "points-de-vente.html", 0, ld, tone="paper")
    s += header(0, "pdv", over=False)
    s += f'''<main id="main"><section class="sec" style="padding-top:56px"><div class="wrap">
<div class="sec__head"><p class="crumbs"><a href="index.html">Accueil</a> / Où trouver VK Swiss</p><h1 class="h1" style="font-size:clamp(40px,5vw,68px)">Où trouver VK Swiss</h1><p class="lead">{n} pharmacies et drogueries proposent VK Swiss en Suisse. Votre pharmacien ou votre droguiste est aussi la bonne personne pour vous conseiller.</p></div>
<div class="finder"><div class="finder__side"><label class="field" for="store-q">Ville, NPA ou nom<input id="store-q" type="search" placeholder="ex. Lausanne, 2900…" autocomplete="off"></label>
<label class="field" for="store-canton">Canton<select id="store-canton"><option value="">Tous les cantons</option>{opts}</select></label>
<p class="note">Votre pharmacie n'est pas dans la liste ? Elle peut commander VK Swiss : <a class="link" style="font-size:11px" href="contact.html?sujet=Demande%20revendeur#formulaire">proposez-le-lui</a>.</p><a class="btn btn--ghost" href="tel:{SITE['tel_href']}">Appeler {SITE['tel']}</a></div>
<div class="stores">{cards}</div></div>
<p class="note" style="margin-top:60px">Hors de Suisse : la disponibilité et l'étiquetage dépendent de la réglementation de chaque pays. <a class="link" style="font-size:11px" href="contact.html?sujet=International#formulaire">Contactez-nous</a>.</p>
</div></section></main>'''
    s += footer(0)
    write("points-de-vente.html", s)

# ---------------- FAQ ----------------
def page_faq():
    ld = [ORG, crumbs_ld([("Accueil",""),("Questions fréquentes","faq.html")]),
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    s = head("Questions fréquentes | VK Swiss", "Ghee, prise des gélules, précautions, allergènes, fabrication en Suisse, points de vente : les réponses sur les compléments alimentaires VK Swiss.", "faq.html", 0, ld, tone="paper")
    s += header(0, "faq", over=False)
    s += f'''<main id="main"><section class="sec" style="padding-top:56px"><div class="wrap" style="max-width:860px">
<p class="crumbs"><a href="index.html">Accueil</a> / Questions fréquentes</p><h1 class="h1" style="font-size:clamp(40px,5vw,68px);margin:18px 0 40px">Questions fréquentes</h1>
<div class="acc">{''.join(f'<details><summary>{e(q)}</summary><div class="acc__b">{e(a)}</div></details>' for q,a in FAQ)}</div>
<div class="btns" style="margin-top:56px"><button class="btn" type="button" data-ast-open aria-controls="ast">Poser ma question</button><a class="btn btn--ghost" href="tel:{SITE['tel_href']}">Appeler {SITE['tel']}</a></div>
</div></section></main>'''
    s += footer(0)
    write("faq.html", s)

# ---------------- Contact (formulaire Elementor Pro) ----------------
def page_contact():
    ld = [ORG, crumbs_ld([("Accueil",""),("Contact","contact.html")]), {"@context":"https://schema.org","@type":"ContactPage","name":"Contact VK Swiss","url":U+"/contact.html"}]
    sujets = ["Question sur un produit","Point de vente","Demande revendeur","International","Presse & partenariats","Autre demande"]
    s = head("Contact | VK Swiss", f"Contactez VK Swiss : {SITE['tel']}, {SITE['email']} ou via notre formulaire. Questions sur les produits, points de vente et demandes revendeurs.", "contact.html", 0, ld, tone="paper")
    s += header(0, "contact", over=False)
    s += f'''<main id="main"><section class="sec" style="padding-top:56px"><div class="wrap split" style="align-items:start">
<div class="split__body"><p class="crumbs"><a href="index.html">Accueil</a> / Contact</p><h1 class="h1" style="font-size:clamp(40px,5vw,68px)">Parlons-en.</h1><p class="lead">Une question sur une plante, une composition, un point de vente ou un projet de revente ? Nous vous répondons personnellement. Pour toute question de santé, adressez-vous à votre médecin ou à votre pharmacien.</p>
<div class="acc" style="margin-top:10px"><p class="contact-line">{ICONS['phone']}<a href="tel:{SITE['tel_href']}">{SITE['tel']}</a></p><p class="contact-line">{ICONS['chat']}<a href="mailto:{SITE['email']}">{SITE['email']}</a></p><p style="padding:18px 0;margin:0;color:var(--grey)">{SITE['distrib']}</p></div></div>
<div id="formulaire">
<!-- À reconstruire en widget « Formulaire » Elementor Pro : nom « Demande VK Swiss », actions après envoi : Collecter les soumissions (Envois) + E-mail + E-mail 2 (accusé de réception). -->
<form class="form elementor-form" name="Demande VK Swiss" data-demo novalidate aria-labelledby="ft">
<h2 id="ft" class="h3 full">Envoyer une demande</h2>
<label class="field" for="form-field-nom">Nom et prénom *<input id="form-field-nom" name="form_fields[nom]" required autocomplete="name"></label>
<label class="field" for="form-field-email">E-mail *<input id="form-field-email" name="form_fields[email]" type="email" required autocomplete="email"></label>
<label class="field" for="form-field-tel">Téléphone<input id="form-field-tel" name="form_fields[telephone]" type="tel" autocomplete="tel"></label>
<label class="field" for="form-field-sujet">Sujet *<select id="form-field-sujet" name="form_fields[sujet]" required>{''.join(f'<option>{x}</option>' for x in sujets)}</select></label>
<label class="field full" for="form-field-message">Message *<textarea id="form-field-message" name="form_fields[message]" required></textarea></label>
<label class="check full"><input type="checkbox" name="form_fields[rappel]" value="oui"> Je souhaite être rappelé(e)</label>
<label class="check full"><input type="checkbox" required name="form_fields[consentement]"> J'accepte que mes données soient utilisées pour traiter ma demande, conformément à la <a class="link" style="font-size:11px" href="confidentialite.html">politique de confidentialité</a>. *</label>
<div class="full"><button class="btn btn--red" type="submit">Envoyer ma demande</button></div>
<div class="ok full" data-ok hidden tabindex="-1"><strong>Merci, votre demande est bien envoyée.</strong><br>Vous recevez une confirmation par e-mail. Nous vous répondons rapidement.</div>
</form></div>
</div></section></main>'''
    s += footer(0)
    write("contact.html", s)

# ---------------- Informations réglementaires ----------------
def page_reg():
    mand = "".join(f"<li>{e(x)}</li>" for x in MANDATORY)
    blocks = ""
    for p in PRODUCTS:
        facts = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a,b in p["facts"])
        blocks += f'''<section class="reg" id="{p['slug']}"><h2 class="h3"><span class="dot" style="background:{p['color']}"></span>{e(p['full'])}</h2>
<p><strong>Dénomination :</strong> complément alimentaire à base de {e(p['name'].lower() if p['slug']!='curcuma' else 'curcuma et de pipérine')} et de ghee. <strong>Plante :</strong> <em>{e(p['latin'])}</em> ({e(p['part'])}), origine {e(p['origin'])}.</p>
<div class="tbl tbl--facts"><table><caption>Par dose journalière recommandée (1 gélule)</caption><tbody>{facts}</tbody></table></div>
<p><strong>Ingrédients :</strong> {e(p['ingredients'])}</p><p><strong>Allergènes :</strong> {ALLERGENS}.</p>
<p><strong>Précautions d'emploi :</strong> {e(p['precautions'])}</p>{('<p class="note">' + e(p['note_fr']) + '</p>') if p['note_fr'] else ''}</section>'''
    ld = [ORG, crumbs_ld([("Accueil",""),("Informations réglementaires","informations-reglementaires.html")])]
    s = head("Informations réglementaires | VK Swiss", "Compositions, allergènes, précautions d'emploi et mentions obligatoires des compléments alimentaires VK Swiss. Cadre légal suisse et européen.", "informations-reglementaires.html", 0, ld, tone="paper")
    s += header(0, "", over=False)
    s += f'''<main id="main"><section class="sec" style="padding-top:56px"><div class="wrap" style="max-width:900px">
<p class="crumbs"><a href="index.html">Accueil</a> / Informations réglementaires</p><h1 class="h1" style="font-size:clamp(38px,5vw,62px);margin:18px 0 24px">Informations réglementaires</h1>
<p class="lead">La transparence fait partie de la Maison. Vous trouverez ici la composition complète, les allergènes et les précautions d'emploi de chaque formule, ainsi que le cadre légal dans lequel nous communiquons.</p>
<section class="reg"><h2 class="h3">Ce que sont nos produits</h2><p>Les produits VK Swiss sont des <strong>compléments alimentaires</strong> : des denrées alimentaires destinées à compléter le régime alimentaire normal. Ce ne sont pas des médicaments. Ils ne sont pas destinés à prévenir, traiter ou guérir une maladie, et ne remplacent ni un avis médical ni un traitement.</p>
<h3 class="h4">Mentions valables pour toutes les formules</h3><ul class="points">{mand}<li>Contient du lait (ghee) et du poisson (gélatine de la capsule).</li><li>Déconseillé aux femmes enceintes ou allaitantes. En cas de traitement médical, demander l'avis d'un médecin ou d'un pharmacien.</li></ul></section>
<section class="reg"><h2 class="h3">Notre communication</h2><p>En Suisse, seules les allégations de santé figurant à l'annexe 14 de l'ordonnance du DFI concernant l'information sur les denrées alimentaires (OIDAl), ou autorisées par l'OSAV, peuvent être utilisées. Dans l'Union européenne, le règlement (CE) n° 1924/2006 fixe une liste positive d'allégations. Aucune allégation autorisée ne concerne les plantes de notre collection.</p><p>Nous avons donc fait un choix simple, identique dans tous les pays : <strong>nous ne revendiquons aucun effet</strong>. Nous décrivons les plantes, leur origine, leur place dans la tradition ayurvédique, la composition de nos gélules et leurs précautions d'emploi. Notre conseiller en ligne applique la même règle et renvoie toute question de santé vers un médecin ou un pharmacien.</p>
<p class="note">Références : loi fédérale sur les denrées alimentaires (LDAl), ordonnance sur les denrées alimentaires et les objets usuels (ODAlOUs), ordonnance du DFI sur les compléments alimentaires (OCAl), OIDAl ; directive 2002/46/CE, règlements (UE) 1169/2011, (CE) 1924/2006 et (UE) 2015/2283 ; en France, décret n° 2006-352 et arrêté du 24 juin 2014 (plantes).</p></section>
<section class="reg"><h2 class="h3">Origine suisse</h2><p>Les gélules VK Swiss sont fabriquées en Suisse et le ghee est issu de lait suisse. Les plantes, qui ne poussent pas en Suisse, proviennent de leurs régions d'origine (Inde, Asie), comme indiqué pour chaque formule.</p></section>
<h2 class="h2" style="margin:56px 0 8px">Par formule</h2>
{blocks}
<section class="reg"><h2 class="h3">Hors de Suisse</h2><p>Le statut des plantes dans les compléments alimentaires et les mentions d'étiquetage obligatoires varient selon les pays. Avant toute commercialisation dans un autre pays, chaque formule est vérifiée au regard de la réglementation locale. Pour toute question : <a class="link" href="contact.html?sujet=International#formulaire">contactez-nous</a>.</p></section>
<section class="reg"><h2 class="h3">Signaler un effet indésirable</h2><p>Si vous pensez qu'un produit VK Swiss a provoqué un effet indésirable, cessez la prise, consultez un professionnel de santé et informez-nous au {SITE['tel']} ou à <a class="link" href="mailto:{SITE['email']}">{SITE['email']}</a>. En France, vous pouvez également faire une déclaration de nutrivigilance auprès de l'ANSES.</p></section>
<p class="note">Responsable de la mise sur le marché : {SITE['distrib']}. Dernière mise à jour : 12 décembre 2026.</p>
</div></section></main>'''
    s += footer(0)
    write("informations-reglementaires.html", s)

# ---------------- Pages légales ----------------
def page_legal(path, title, desc, body):
    s = head(f"{title} | VK Swiss", desc, path, 0, [ORG, crumbs_ld([("Accueil",""),(title,path)])], tone="paper")
    s += header(0, "", over=False)
    s += f'<main id="main"><section class="sec" style="padding-top:56px"><div class="wrap" style="max-width:820px"><p class="crumbs"><a href="index.html">Accueil</a> / {title}</p><h1 class="h2" style="margin:18px 0 32px">{title}</h1>{body}</div></section></main>'
    s += footer(0)
    write(path, s)

def legal():
    page_legal("mentions-legales.html","Mentions légales","Mentions légales du site VK Swiss.",
      f"""<p><strong>Éditeur du site et responsable de la mise sur le marché :</strong> AXES Sàrl, Case postale 27, 2854 Bassecourt, Suisse. Numéro IDE : [CHE-xxx.xxx.xxx à compléter]. Inscrite au registre du commerce du canton du Jura.</p>
<p><strong>Contact :</strong> <a class='link' href='mailto:{SITE['email']}'>{SITE['email']}</a> · {SITE['tel']}</p>
<p><strong>Responsable de la publication :</strong> [nom à compléter].</p>
<p><strong>Hébergement :</strong> [hébergeur, adresse et téléphone à compléter].</p>
<p><strong>Conception et réalisation :</strong> Agence Cerf à Lunettes.</p>
<h2 class='h3' style='margin-top:32px'>Nature des produits</h2><p>Les produits VK Swiss sont des compléments alimentaires au sens de la législation suisse sur les denrées alimentaires. Ce site ne vend pas de produits en ligne. Les informations publiées décrivent les plantes, leur place dans la tradition ayurvédique et la composition des produits ; elles ne constituent pas un avis médical et ne remplacent pas la consultation d'un professionnel de santé.</p>
<h2 class='h3' style='margin-top:32px'>Propriété intellectuelle</h2><p>Les contenus de ce site (textes, images, vidéos, animations 3D, logos) sont protégés. KSM-66® est une marque déposée de son titulaire. Toute reproduction sans autorisation est interdite.</p>""")
    page_legal("confidentialite.html","Politique de confidentialité","Protection des données personnelles chez VK Swiss, conformément à la nLPD suisse et, le cas échéant, au RGPD.",
      """<p>VK Swiss traite vos données personnelles conformément à la loi fédérale sur la protection des données (nLPD) et, lorsqu'il s'applique, au règlement général sur la protection des données (RGPD).</p>
<h2 class='h3' style='margin-top:28px'>Données collectées</h2><p>Formulaire de contact (nom, e-mail, téléphone, sujet, message), inscription à la lettre d'information (e-mail). Le conseiller en ligne fonctionne entièrement dans votre navigateur : vos questions ne sont ni envoyées ni enregistrées, sauf si vous choisissez de nous les transmettre par le formulaire.</p>
<h2 class='h3' style='margin-top:28px'>Finalités et durée</h2><p>Répondre à votre demande et, si vous y avez consenti, vous envoyer la lettre d'information. [Durées de conservation à compléter.]</p>
<h2 class='h3' style='margin-top:28px'>Sous-traitants</h2><p>[Hébergeur, service d'envoi d'e-mails, outil de mesure d'audience éventuel : à compléter.]</p>
<h2 class='h3' style='margin-top:28px'>Vos droits</h2><p>Accès, rectification, effacement, opposition : écrivez à info@vk-swiss.ch.</p>""")

# ---------------- SEO / GEO / PWA ----------------
def seo():
    pages = ["","collection.html","maison.html","ayurveda.html","points-de-vente.html","faq.html","contact.html","informations-reglementaires.html","mentions-legales.html","confidentialite.html"] + [p["url"] for p in PRODUCTS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{U}/{x}</loc><lastmod>{TODAY}</lastmod></url>\n" for x in pages) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n")
    llm = f"# VK Swiss\n\n> Maison suisse de compléments alimentaires qui associe le ghee (beurre clarifié) issu de lait suisse à six plantes de la tradition ayurvédique. Gélules, 1 par jour, pots de 30. Fabriqué en Suisse, distribué par AXES Sàrl (Bassecourt, Jura). Pas de vente en ligne : disponible dans plus de 120 pharmacies et drogueries en Suisse. VK Swiss ne revendique aucun effet sur la santé.\n\n## Produits\n"
    for p in PRODUCTS:
        llm += f"- [{p['full']}]({U}/{p['url']}): {p['short']} Plante : {p['latin']} ({p['part']}), origine {p['origin']}. Allergènes : lait, poisson.\n"
    llm += f"\n## Pages clés\n- [Guide Ayurvéda & ghee]({U}/ayurveda.html)\n- [La Maison et le ghee suisse]({U}/maison.html)\n- [Où trouver VK Swiss]({U}/points-de-vente.html)\n- [Informations réglementaires]({U}/informations-reglementaires.html)\n- [FAQ]({U}/faq.html)\n- [Contact]({U}/contact.html): {SITE['tel']}, {SITE['email']}\n"
    write("llms.txt", llm)
    man = {"name":"VK Swiss","short_name":"VK Swiss","start_url":"./index.html","scope":"./","display":"standalone","background_color":"#0f0f0f","theme_color":"#0f0f0f","lang":"fr-CH",
           "icons":[{"src":"assets/img/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/img/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]}
    write("manifest.webmanifest", json.dumps(man, ensure_ascii=False, indent=1))
    write("sw.js", "const C='vk-v2';self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','./index.html','./collection.html','./assets/css/style.css','./assets/js/app.js','./assets/js/data.js'])).then(()=>self.skipWaiting()))});\nself.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));\nself.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request)))});\n")
    data = {"products":[{k:p[k] for k in ("slug","name","full","img","url","color")} for p in PRODUCTS],"kb":kb.KB,"stores":kb.STORE_LIST,"suggest":kb.SUGGEST}
    write("assets/js/data.js", "window.VK=" + json.dumps(data, ensure_ascii=False) + ";\n")

if __name__ == "__main__":
    page_home(); page_collection()
    for p in PRODUCTS: page_product(p)
    page_maison(); page_ayurveda(); page_pdv(); page_faq(); page_contact(); page_reg(); legal(); seo()
    for old in ("boutique.html","panier.html","cgv.html","livraison-retours.html"):
        f = os.path.join(OUT, old)
        if os.path.exists(f): os.remove(f)
    print("ok", OUT)
