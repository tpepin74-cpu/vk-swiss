# -*- coding: utf-8 -*-
"""Base de connaissances du conseiller VK Swiss, générée à partir des contenus du site.
Aucune réponse ne relie une plante à un effet, un symptôme ou un besoin de santé :
ces questions reçoivent la réponse « santé » (renvoi au médecin / pharmacien) et l'offre d'un contact humain.
"""
from data import SITE, PRODUCTS, FAQ, STORES

TEL = SITE["tel"]
def P(slug): return [p for p in PRODUCTS if p["slug"] == slug][0]

KB = []
def add(id, keys, title, answer, links=None, topic=None, product=None, aspect=None, sensitive=False):
    KB.append({"id": id, "k": keys, "t": title, "a": answer, "l": links or [], "topic": topic or title,
               "p": product, "x": aspect, "s": sensitive})

ASPECTS = {
  "info":  "presentation decouvrir quoi c'est plante description histoire origine tradition univers",
  "compo": "composition ingredient contient dosage mg extrait allergene gelule lactose gelatine poisson",
  "prec":  "precaution contre-indication danger risque enceinte allaitement traitement medicament effet secondaire deconseille enfant anticoagulant interaction compatible pilule contraception",
  "usage": "prendre prise posologie dose combien gelule quand moment matin soir jour duree",
  "achat": "prix tarif cout coute chf acheter commander vente ligne trouver disponible",
}
for p in PRODUCTS:
    n, s = p["name"], p["slug"]; u = "produits/%s.html" % s
    base = f"{n.lower()} {p['latin'].lower()}"
    lk = [[f"Découvrir l'univers {n}", u]]
    add(f"{s}-info", base + " " + ASPECTS["info"], n,
        f"<strong>{p['full']}</strong><br>{p['short']}<br><br>{p['story']}", lk, f"Question sur {n}", s, "info")
    add(f"{s}-compo", base + " " + ASPECTS["compo"], f"Composition {n}",
        f"<strong>Composition de {n} (par gélule)</strong><br>{p['ingredients']}<br><em>Allergènes : lait (ghee) et poisson (gélatine).</em> Ne convient pas aux régimes végétariens ou végétaliens.", lk, f"Composition {n}", s, "compo")
    add(f"{s}-prec", base + " " + ASPECTS["prec"], f"Précautions {n}",
        f"<strong>Précautions d'emploi — {n}</strong><br>{p['precautions']}<br><br>En cas de doute, demandez l'avis de votre médecin ou de votre pharmacien.", lk + [["Informations réglementaires", "informations-reglementaires.html#" + s]], f"Précautions {n}", s, "prec", True)
    add(f"{s}-usage", base + " " + ASPECTS["usage"], f"Utilisation {n}",
        f"<strong>Comment prendre {n} ?</strong><br>1 gélule par jour, avec un verre d'eau. Ne pas dépasser la dose journalière recommandée. Un pot contient 30 gélules.", lk, f"Utilisation {n}", s, "usage")
    add(f"{s}-achat", base + " " + ASPECTS["achat"], f"Où trouver {n}",
        f"<strong>{n}</strong> est disponible en pharmacie et en droguerie. Ce site ne vend pas en ligne : indiquez-moi votre ville ou votre NPA et je vous donne les points de vente les plus proches. Les prix sont fixés par les points de vente.",
        [["Trouver un point de vente", "points-de-vente.html"]], f"Point de vente ({n})", s, "achat")

for i, (q, a) in enumerate(FAQ):
    add(f"faq-{i}", q.lower() + " " + a.lower(), q, f"<strong>{q}</strong><br>{a}", [["Toutes les questions fréquentes", "faq.html"]], q)

add("ghee", "ghee beurre clarifie lait suisse alpage pourquoi matiere grasse", "Le ghee suisse",
    "Le ghee est un beurre clarifié : chauffé lentement, le beurre perd son eau et ses protéines de lait pour ne garder qu'une matière grasse pure et dorée. Il accompagne traditionnellement les plantes dans l'ayurvéda. Le ghee des gélules VK Swiss est issu de lait suisse.",
    [["De l'alpage à la gélule", "maison.html"], ["Le guide ayurvéda & ghee", "ayurveda.html"]], "Question sur le ghee")
add("ayurveda", "ayurveda ayurvedique tradition inde medecine traditionnelle plante dosha", "L'ayurvéda",
    "L'ayurvéda, « science de la vie » en sanskrit, est un système traditionnel né en Inde il y a plusieurs millénaires. Il accorde une grande place à l'alimentation, au rythme de vie et aux plantes, très souvent préparées avec du ghee.",
    [["Lire le guide", "ayurveda.html"]], "Question sur l'ayurvéda")
add("ksm66", "ksm-66 ksm66 extrait standardise withanolide bacoside acide fulvique saponine qualite", "Extraits standardisés",
    "Un extrait standardisé garantit une teneur constante en composés caractéristiques de la plante, d'un lot à l'autre. Ashwagandha : extrait KSM-66®, racines uniquement, 5 % de withanolides. Bacopa : 20 % de bacosides. Shilajit : 170 mg d'acide fulvique par gélule. Tribulus : 315 mg de saponines par gélule.",
    [["En savoir plus", "ayurveda.html#extraits"]], "Question qualité des extraits")
add("suisse", "suisse fabrique fabrication origine qualite provenance swiss made ou produit fabricant axes bassecourt", "Fabrication suisse",
    f"Les compléments VK Swiss sont fabriqués en Suisse. Le ghee est issu de lait suisse ; les plantes viennent de leurs régions d'origine (Inde, Asie). Distribution : {SITE['distrib']}.",
    [["Découvrir la Maison", "maison.html"]], "Question origine")
add("achat", "acheter commander commande vente en ligne boutique panier prix tarif livraison payer paiement twint", "Acheter VK Swiss",
    "Ce site présente la Maison et ses produits : il ne vend pas en ligne. VK Swiss est disponible dans plus de 120 pharmacies et drogueries en Suisse, qui fixent leurs prix. Indiquez-moi votre ville ou votre NPA pour trouver la plus proche, ou demandez à votre pharmacie de le commander.",
    [["Trouver un point de vente", "points-de-vente.html"]], "Où acheter")
add("etranger", "etranger france monaco italie luxembourg belgique international europe allemagne", "International",
    "VK Swiss est distribué principalement en Suisse. Pour une question sur un autre pays, contactez-nous : la réglementation des compléments alimentaires varie d'un pays à l'autre.",
    [["Informations réglementaires", "informations-reglementaires.html"]], "Disponibilité à l'étranger")
add("pro", "revendeur pharmacie pharmacien droguerie droguiste professionnel distributeur grossiste b2b referencer cabinet therapeute", "Revendeurs",
    "Vous souhaitez référencer VK Swiss dans votre pharmacie ou votre droguerie ? Envoyez-nous une demande : nous vous transmettons les conditions et les fiches produits.",
    [["Faire une demande revendeur", "contact.html?sujet=Demande%20revendeur#formulaire"]], "Demande revendeur")
add("contact", "contact telephone appeler numero mail email adresse joindre horaire parler conseiller humain", "Nous contacter",
    f"Appelez-nous au <a href=\"tel:{SITE['tel_href']}\">{TEL}</a> ou écrivez à <a href=\"mailto:{SITE['email']}\">{SITE['email']}</a>. Vous pouvez aussi envoyer une demande via notre formulaire.",
    [["Formulaire de contact", "contact.html#formulaire"]], "Demande de contact")
add("collection", "produit gamme collection catalogue liste formule tous quels univers", "La collection",
    "La collection compte six formules, chacune associée au ghee issu de lait suisse et à un univers : <strong>Ashwagandha</strong> (la forêt), <strong>Shilajit</strong> (la roche), <strong>Bacopa</strong> (le lac), <strong>Shatavari</strong> (la rose des Alpes), <strong>Tribulus</strong> (le soleil) et <strong>Curcuma + pipérine</strong> (l'ambre).",
    [["Voir la collection", "collection.html"]], "Question collection")
add("combiner", "combiner associer plusieurs deux ensemble cumuler melanger meme temps", "Combiner des formules",
    "Chaque formule est conçue pour être prise seule, à raison d'une gélule par jour. Avant d'en associer plusieurs, surtout en cas de traitement, demandez conseil à votre pharmacien ou à votre médecin.", [], "Combiner des formules", sensitive=True)
add("conservation", "conserver conservation temperature frigo peremption date stocker", "Conservation",
    "À conserver à température ambiante (15–25 °C), à l'abri de la lumière et de l'humidité, hors de portée des jeunes enfants. La date de durabilité minimale figure sur l'emballage.", [], "Conservation")
add("vegan", "vegan vegetalien vegetarien halal casher gelatine poisson animal", "Régimes alimentaires",
    "Les gélules contiennent du ghee (matière grasse laitière) et une capsule en gélatine de poisson : elles ne conviennent pas aux régimes végétariens ou végétaliens. Pour les régimes religieux, contactez-nous.", [], "Question régime alimentaire")
add("sante", "sante maladie medicament traitement medecin diagnostic douleur diabete tension hypertension cancer soigner guerir symptome stress anxiete sommeil dormir fatigue energie concentration memoire libido fertilite menopause regles hormone immunite digestion articulation inflammation poids maigrir sport muscle testosterone effet bienfait vertu efficace resultat",
    "Santé", "Je ne peux pas vous dire qu'une plante agit sur un symptôme ou un besoin de santé : un complément alimentaire n'est pas un médicament et la loi encadre strictement ce type d'affirmation. Pour toute question de santé, parlez-en à votre médecin ou à votre pharmacien. Je peux en revanche vous présenter chaque plante, sa composition et ses précautions d'emploi.",
    [["Voir la collection", "collection.html"], ["Précautions par produit", "informations-reglementaires.html"]], "Question santé", sensitive=True)
add("choisir", "choisir choix aide aider hesite hesitation conseil conseiller quelle formule laquelle prendre recommander debuter commencer", "Choisir sa formule",
    "Je ne peux pas vous recommander une formule selon un besoin de santé. Le bon interlocuteur est votre pharmacien ou votre médecin, qui connaît votre situation. Je peux vous présenter les six plantes, leur composition et leurs précautions, ou vous mettre en contact avec l'équipe VK Swiss.",
    [["Découvrir les six univers", "collection.html"], ["Trouver une pharmacie", "points-de-vente.html"]], "Aide au choix d'une formule")
add("hello", "bonjour salut hello bonsoir coucou aide aider", "Bonjour",
    "Bonjour ! Je réponds à vos questions sur les plantes VK Swiss, leur composition, le ghee suisse, les précautions d'emploi et nos points de vente. Que souhaitez-vous savoir ?", [], "Demande de conseil")

STORE_LIST = [[n, a, c] for c, lst in STORES.items() for n, a in lst]
SUGGEST = ["Qu'est-ce que le ghee ?", "Composition de l'ashwagandha", "Je suis enceinte, puis-je en prendre ?",
           "Pharmacie à Lausanne", "Quels sont les allergènes ?", "Où sont-ils fabriqués ?"]
