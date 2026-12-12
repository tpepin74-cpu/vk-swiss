# -*- coding: utf-8 -*-
"""Contenus du site VK Swiss — version vitrine (sans e-commerce), rédigée sans allégation de santé.

Règles de rédaction appliquées (voir informations-reglementaires.html et GUIDE-WORDPRESS.md) :
- Suisse : seules les allégations de santé de l'annexe 14 OIDAl (ou autorisées par l'OSAV) sont admises ;
  aucune ne concerne ces plantes. Une mention de « bien-être général » n'est admise qu'accompagnée
  d'une allégation autorisée (art. 34 OIDAl) : nous n'en faisons donc aucune.
- UE / France : règlement (CE) 1924/2006, liste positive ; allégations « botaniques » en attente non
  reprises ici, par prudence et pour une communication identique dans tous les pays.
- On décrit : la plante (nom, partie utilisée, origine), l'histoire et la place culturelle de la plante
  dans l'ayurvéda (fait historique, sans effet revendiqué), la composition et le ghee. Jamais d'effet.
"""

SITE = {
    "name": "VK Swiss",
    "url": "https://www.vk-swiss.ch",
    "tel": "+41 79 289 04 49",
    "tel_href": "+41792890449",
    "email": "info@vk-swiss.ch",
    "distrib": "AXES Sàrl, Case postale 27, 2854 Bassecourt, Suisse",
}

CAPSULE = "gélatine (poisson), glycérol, eau, sorbitol"
ALLERGENS = "lait (ghee) et poisson (gélatine de la capsule)"
MANDATORY = [
    "Complément alimentaire.",
    "Dose journalière recommandée : 1 gélule par jour, avec un verre d'eau.",
    "Ne pas dépasser la dose journalière recommandée.",
    "Les compléments alimentaires ne doivent pas être utilisés comme substituts d'un régime alimentaire varié et équilibré et d'un mode de vie sain.",
    "Tenir hors de portée des jeunes enfants.",
    "À conserver à température ambiante (15–25 °C), à l'abri de la lumière et de l'humidité.",
]

# Univers visuels (une page = un univers, cohérents et toujours suisses)
UNIVERSES = {
    "accueil":     {"name": "Des cimes à la gélule", "place": "Alpes suisses, à l'aube", "fx": "snow",  "tone": "dawn"},
    "maison":      {"name": "Le chalet",             "place": "Une laiterie d'alpage",   "fx": "dust",  "tone": "amber"},
    "ayurveda":    {"name": "La serre",              "place": "Une serre sur l'alpage",  "fx": "bokeh", "tone": "mist"},
    "ashwagandha": {"name": "La forêt",              "place": "Forêts de sapins du Jura", "fx": "bokeh", "tone": "forest"},
    "shilajit":    {"name": "La roche",              "place": "Haute montagne, à la tombée de la nuit", "fx": "stars", "tone": "night"},
    "bacopa":      {"name": "Le lac",                "place": "Un lac glaciaire",         "fx": "bokeh", "tone": "glacier"},
    "shatavari":   {"name": "La rose des Alpes",     "place": "Un versant en fleurs, au lever du jour", "fx": "petals", "tone": "rose"},
    "tribulus":    {"name": "Le soleil",             "place": "Les terrasses du Valais",  "fx": "dust",  "tone": "sun"},
    "curcuma":     {"name": "L'ambre",               "place": "La cuisine du chalet",     "fx": "dust",  "tone": "amber"},
}

PRODUCTS = [
  {
    "slug": "ashwagandha", "name": "Ashwagandha", "full": "Ashwagandha KSM-66® & ghee suisse",
    "latin": "Withania somnifera (L.) Dunal", "part": "racine", "origin": "Inde", "color": "#61A331",
    "tagline": "La racine, de la forêt indienne aux forêts du Jura.",
    "short": "Extrait de racine d'ashwagandha KSM-66® (340 mg), standardisé à 5 % de withanolides, et 510 mg de ghee issu de lait suisse, par gélule.",
    "story": "L'ashwagandha est un arbuste de la famille des solanacées, dont on utilise la racine. Elle occupe une place importante dans les textes de la tradition ayurvédique. Nous avons retenu l'extrait KSM-66®, obtenu exclusivement à partir de racines, sans feuilles, et standardisé à 5 % de withanolides, ses composés caractéristiques. Comme le veut l'usage ayurvédique, la plante est associée au ghee.",
    "chapters": [
      ("Univers · La forêt", "Ashwagandha.", "Withania somnifera. Une racine pâle, à l'odeur de terre."),
      ("La tradition", "Une plante des textes ayurvédiques.", "En Inde, sa racine est connue depuis des siècles. Ici, elle rejoint la mousse et les sapins du Jura."),
      ("Au laboratoire", "KSM-66®, racines uniquement.", "Un extrait standardisé à 5 % de withanolides : une teneur constante, d'un lot à l'autre."),
      ("La gélule", "Unie à 510 mg de ghee suisse.", "340 mg d'extrait de racine bio et le ghee, réunis dans une seule gélule."),
    ],
    "facts": [("Extrait de racine KSM-66® bio", "340 mg"), ("dont withanolides", "5 %"), ("Ghee (matière grasse laitière anhydre)", "510 mg")],
    "ingredients": "Ghee (matière grasse laitière anhydre, lait) 510 mg, extrait de racine d'ashwagandha bio (Withania somnifera, KSM-66®, 5 % de withanolides) 340 mg, huile de colza raffinée, émulsifiant : lécithine de tournesol. Capsule : " + CAPSULE + ".",
    "precautions": "Demander conseil à un spécialiste en cas de grossesse ou d'allaitement, avant 16 ans ou en cas de traitement médical. Ne pas dépasser la dose journalière indiquée. Les compléments alimentaires ne remplacent pas une alimentation variée et équilibrée.",
    "note_fr": "France : l'ANSES (avis d'avril 2024) recommande notamment aux femmes enceintes ou allaitantes et aux personnes présentant des troubles thyroïdiens ou cardiaques de ne pas consommer de compléments contenant de l'ashwagandha. Au Danemark, l'ashwagandha est interdite dans les denrées alimentaires.",
  },
  {
    "slug": "shilajit", "name": "Shilajit", "full": "Shilajit & ghee suisse",
    "latin": "Asphaltum punjabianum (mumijo)", "part": "résine minérale purifiée", "origin": "Himalaya (Inde)", "color": "#634897",
    "tagline": "La résine des hautes roches, à l'heure où les étoiles s'allument.",
    "short": "Extrait de shilajit (340 mg), dont 170 mg d'acide fulvique, et 500 mg de ghee issu de lait suisse, par gélule.",
    "story": "Le shilajit, appelé aussi mumijo, est une résine brun-noir qui s'écoule lentement des parois rocheuses de haute altitude. Il est cité dans les textes classiques de l'ayurvéda. Il contient naturellement de l'acide fulvique et des minéraux. Chez VK Swiss, la résine des sommets rencontre le ghee issu de lait suisse.",
    "chapters": [
      ("Univers · La roche", "Shilajit.", "Une résine née de la roche, très haut, là où la neige ne fond jamais tout à fait."),
      ("La tradition", "Un trésor des textes ayurvédiques.", "Appelé mumijo dans d'autres traditions, il est recueilli puis purifié."),
      ("Au laboratoire", "170 mg d'acide fulvique.", "340 mg d'extrait de shilajit par gélule, dont 170 mg d'acide fulvique."),
      ("La gélule", "Unie à 500 mg de ghee suisse.", "La résine des cimes et le ghee des alpages, dans une seule gélule."),
    ],
    "facts": [("Extrait de shilajit", "340 mg"), ("dont acide fulvique", "170 mg"), ("Ghee (beurre clarifié)", "500 mg")],
    "ingredients": "Ghee (beurre clarifié, matière grasse laitière anhydre, lait) 500 mg, huile de colza, extrait de shilajit (Asphaltum punjabianum) 340 mg dont acide fulvique 170 mg, émulsifiant : lécithine de tournesol. Capsule : " + CAPSULE + ".",
    "precautions": "Déconseillé aux femmes enceintes ou allaitantes et aux moins de 16 ans. Déconseillé en cas d'hypertension, de déséquilibre hormonal, d'ulcère ou de gastrite, de goutte, de maladie rénale ou hépatique, de diabète, de cholestérol ou d'hypothyroïdie. Sous traitement médical, demander conseil à un spécialiste. Ne pas dépasser la dose journalière indiquée.",
    "note_fr": "UE : le shilajit (mumijo) figure au catalogue « Novel Food » de la Commission européenne comme admis uniquement dans les compléments alimentaires. Vérifier ce statut pays par pays avant toute commercialisation hors de Suisse.",
  },
  {
    "slug": "bacopa", "name": "Bacopa", "full": "Bacopa (brahmi) & ghee suisse",
    "latin": "Bacopa monnieri (L.) Wettst.", "part": "parties aériennes", "origin": "Inde", "color": "#42C0EF",
    "tagline": "Une petite plante des rives, au bord d'un lac glaciaire.",
    "short": "Extrait de Bacopa monnieri (200 mg), standardisé à 20 % de bacosides, et 500 mg de ghee issu de lait suisse, par gélule.",
    "story": "Le bacopa, appelé brahmi en Inde, est une petite plante rampante aux feuilles charnues qui pousse au bord de l'eau. Il fait partie des plantes décrites dans la tradition ayurvédique. Notre extrait est standardisé à 20 % de bacosides, les composés naturellement présents dans la plante, et associé au ghee issu de lait suisse.",
    "chapters": [
      ("Univers · Le lac", "Bacopa.", "Bacopa monnieri, que l'Inde appelle brahmi. Une plante des rives."),
      ("La tradition", "Une plante de l'eau et des berges.", "Ses petites feuilles rondes flottent là où l'eau est calme et claire."),
      ("Au laboratoire", "20 % de bacosides.", "Un extrait standardisé : la même teneur en bacosides à chaque lot."),
      ("La gélule", "Unie à 500 mg de ghee suisse.", "200 mg d'extrait et le ghee, réunis dans une seule gélule."),
    ],
    "facts": [("Extrait de Bacopa monnieri", "200 mg"), ("dont bacosides", "20 %"), ("Ghee (beurre clarifié)", "500 mg")],
    "ingredients": "Ghee (beurre clarifié, matière grasse laitière anhydre, lait) 500 mg, huile de colza, extrait de Bacopa monnieri 200 mg, émulsifiant : lécithine de tournesol. Capsule : " + CAPSULE + ".",
    "precautions": "Réservé à l'adulte. Déconseillé aux femmes enceintes ou allaitantes et aux personnes traitées par sédatifs, antidépresseurs ou anticonvulsivants. Peut influencer la vigilance : prudence en cas de conduite. En cas de troubles gastro-intestinaux, réduire ou interrompre la prise. Ne pas dépasser la dose journalière indiquée.",
    "note_fr": "",
  },
  {
    "slug": "shatavari", "name": "Shatavari", "full": "Shatavari & ghee suisse",
    "latin": "Asparagus racemosus Willd.", "part": "racine", "origin": "Inde", "color": "#D78AB5",
    "tagline": "Une asperge sauvage, parmi les roses des Alpes au lever du jour.",
    "short": "Poudre de racine de shatavari (350 mg) et 420 mg de ghee issu de lait suisse, par gélule.",
    "story": "Le shatavari est une asperge sauvage d'Inde, aux feuillages fins et plumeux, dont on utilise la racine. Son nom sanskrit est souvent traduit par « celle qui a cent racines ». Il occupe une place importante dans la tradition ayurvédique. Nous l'associons au ghee issu de lait suisse.",
    "chapters": [
      ("Univers · La rose des Alpes", "Shatavari.", "Asparagus racemosus, une asperge sauvage aux feuillages plumeux."),
      ("La tradition", "« Celle qui a cent racines ».", "C'est ainsi que l'on traduit souvent son nom sanskrit."),
      ("Au laboratoire", "350 mg de racine.", "La racine est séchée puis réduite en une poudre fine."),
      ("La gélule", "Unie à 420 mg de ghee suisse.", "La racine et le ghee, réunis dans une seule gélule."),
    ],
    "facts": [("Poudre de racine de shatavari", "350 mg"), ("Ghee (beurre clarifié)", "420 mg")],
    "ingredients": "Huile de colza, ghee (beurre clarifié, matière grasse laitière anhydre, lait) 420 mg, poudre de racine de shatavari (Asparagus racemosus Willd.) 350 mg, émulsifiant : lécithine de tournesol. Capsule : " + CAPSULE + ".",
    "precautions": "Déconseillé aux femmes enceintes ou allaitantes et aux moins de 16 ans. Déconseillé en cas de cancer hormonodépendant ou de troubles de la coagulation. Sous traitement médical, demander conseil à un spécialiste. Ne pas dépasser la dose journalière indiquée.",
    "note_fr": "",
  },
  {
    "slug": "tribulus", "name": "Tribulus", "full": "Tribulus & ghee suisse",
    "latin": "Tribulus terrestris L.", "part": "parties aériennes et fruits", "origin": "Asie", "color": "#F5D94C",
    "tagline": "Une fleur jaune des terres sèches, sous le soleil du Valais.",
    "short": "Extrait de Tribulus terrestris (350 mg), dont 315 mg de saponines, et 500 mg de ghee issu de lait suisse, par gélule.",
    "story": "Le tribulus est une plante rampante des terrains secs et ensoleillés, aux petites fleurs jaunes à cinq pétales. On le rencontre dans la tradition ayurvédique comme dans d'autres traditions. Notre extrait contient des saponines végétales et est associé au ghee issu de lait suisse.",
    "chapters": [
      ("Univers · Le soleil", "Tribulus.", "Tribulus terrestris. Une fleur jaune qui aime la pierre chaude."),
      ("La tradition", "Une plante des terres sèches.", "Des plaines d'Asie aux terrasses ensoleillées : une plante de soleil."),
      ("Au laboratoire", "315 mg de saponines.", "350 mg d'extrait par gélule, dont 315 mg de saponines végétales."),
      ("La gélule", "Unie à 500 mg de ghee suisse.", "L'extrait et le ghee, réunis dans une seule gélule."),
    ],
    "facts": [("Extrait de Tribulus terrestris", "350 mg"), ("dont saponines", "315 mg"), ("Ghee (beurre clarifié)", "500 mg")],
    "ingredients": "Ghee (beurre clarifié, matière grasse laitière anhydre, lait) 500 mg, extrait de Tribulus terrestris 350 mg dont saponines 315 mg, huile de colza, émulsifiant : lécithine de tournesol. Capsule : " + CAPSULE + ".",
    "precautions": "Toute personne sous traitement médical ou présentant une pathologie hormonodépendante doit demander conseil à un professionnel de santé. En cas de troubles digestifs ou d'agitation, réduire ou arrêter la prise. Ne pas dépasser la dose recommandée.",
    "note_fr": "",
  },
  {
    "slug": "curcuma", "name": "Curcuma", "full": "Curcuma, pipérine & ghee suisse",
    "latin": "Curcuma longa L. + Piper nigrum L.", "part": "rhizome ; fruit (poivre noir)", "origin": "Inde, Asie", "color": "#E77F0A",
    "tagline": "L'épice d'or, sur la table en bois d'un chalet.",
    "short": "Poudre de curcuma (340 mg), pipérine extraite du poivre noir et 493 mg de ghee issu de lait suisse, par gélule.",
    "story": "Le curcuma est le rhizome d'une plante de la famille du gingembre, à la chair orange vif. La cuisine indienne l'associe depuis toujours au poivre noir et à une matière grasse, souvent le ghee. VK Swiss reprend ce trio culinaire dans une gélule : curcuma, pipérine du poivre noir et ghee issu de lait suisse.",
    "chapters": [
      ("Univers · L'ambre", "Curcuma.", "Curcuma longa. Un rhizome à la chair orange, cousin du gingembre."),
      ("La tradition", "Un trio venu de la cuisine.", "Curcuma, poivre noir et ghee : une association aussi ancienne que la cuisine indienne."),
      ("Au laboratoire", "340 mg de curcuma, avec pipérine.", "La poudre du rhizome et la pipérine, extraite du poivre noir."),
      ("La gélule", "Unie à 493 mg de ghee suisse.", "Le trio, réuni dans une seule gélule."),
    ],
    "facts": [("Poudre de curcuma", "340 mg"), ("Pipérine (extrait de poivre noir)", "présente"), ("Ghee (matière grasse laitière anhydre)", "493 mg")],
    "ingredients": "Ghee (matière grasse laitière anhydre, lait) 493 mg, curcuma en poudre 340 mg, pipérine (extrait de poivre noir), huile de colza raffinée, lécithine de tournesol. Capsule : " + CAPSULE + ".",
    "precautions": "Réservé à l'adulte. Déconseillé aux femmes enceintes ou allaitantes, en cas de maladie de Crohn ou de pathologie des voies biliaires, et aux personnes traitées par anticoagulants, anticancéreux ou immunosuppresseurs. Sous traitement médical, demander conseil à un spécialiste. Ne pas dépasser la dose journalière indiquée.",
    "note_fr": "",
  },
]

FAQ = [
  ("Qu'est-ce que le ghee ?", "Le ghee est un beurre clarifié : on chauffe lentement le beurre pour en retirer l'eau et les protéines du lait, jusqu'à obtenir une matière grasse pure, dorée et stable. Il occupe une place centrale dans la cuisine indienne et dans la tradition ayurvédique. Le ghee des gélules VK Swiss est issu de lait suisse."),
  ("Pourquoi associer des plantes à du ghee ?", "Dans la tradition ayurvédique, les plantes sont très souvent préparées avec une matière grasse, et le ghee est la plus utilisée. VK Swiss reprend cette association traditionnelle : chaque gélule contient la plante et le ghee. Il s'agit d'un choix de recette, pas d'une promesse d'effet."),
  ("Comment prendre les gélules VK Swiss ?", "Une gélule par jour, avec un verre d'eau. Ne dépassez pas la dose journalière recommandée. Un pot contient 30 gélules."),
  ("Puis-je combiner plusieurs formules ?", "Chaque formule est conçue pour être prise seule, à raison d'une gélule par jour. Avant d'en associer plusieurs, et en particulier si vous suivez un traitement, demandez conseil à votre pharmacien ou à votre médecin."),
  ("Les gélules conviennent-elles aux femmes enceintes ou allaitantes ?", "Non. Les formules VK Swiss sont déconseillées aux femmes enceintes ou allaitantes. Les personnes sous traitement médical doivent demander l'avis d'un médecin ou d'un pharmacien avant toute prise."),
  ("Quels sont les allergènes ?", "Le ghee est une matière grasse laitière (lait) et la capsule est en gélatine de poisson. Les gélules ne conviennent donc ni aux personnes allergiques au lait ou au poisson, ni aux régimes végétariens ou végétaliens."),
  ("Les compléments VK Swiss soignent-ils une maladie ?", "Non. Un complément alimentaire n'est pas un médicament : il ne prévient, ne traite et ne guérit aucune maladie. Pour toute question de santé, adressez-vous à votre médecin ou à votre pharmacien."),
  ("Où sont fabriqués les produits VK Swiss ?", "Les compléments VK Swiss sont fabriqués en Suisse. Le ghee est issu de lait suisse ; les plantes proviennent de leurs régions d'origine (Inde, Asie). Les produits sont distribués par AXES Sàrl, à Bassecourt (Jura)."),
  ("Peut-on acheter VK Swiss sur ce site ?", "Non, ce site présente la Maison et ses produits. VK Swiss est disponible en pharmacie et en droguerie : consultez la page Points de vente ou demandez à votre pharmacie de le commander."),
  ("Où trouver VK Swiss ?", "Dans plus de 120 pharmacies et drogueries en Suisse (Jura, Berne, Valais, Genève, Vaud, Neuchâtel, Fribourg, Tessin, Zurich, Bâle…). Consultez la page Points de vente."),
]
# Points de vente Suisse (relevés sur vk-swiss.ch)
STORES = {
 "Jura": [("Au jardin de Cérès","Rue des Tanneurs 3, 2900 Porrentruy"),("Droguerie de l'Aubier","Rte Principale 43, 2824 Vicques"),("Droguerie L'Etamine","Rue Préfet-Comte 12, 2852 Courtételle"),("PharmaciePlus Voirol SA","Rue Colonel-Hoffmeyer 39, 2854 Bassecourt"),("Pharmacie Erard","Rue du 23 Juin 24, 2942 Alle"),("Pharmacie St-Hubert","Rue du Doubs 1, 2340 Le Noirmont"),("Pharmacie de la Gare","Avenue de la Gare 13, 2740 Moutier"),("Pharmacie du Canal","Rte de Delémont 13, 2830 Courrendlin"),("Pharmacie du Centre","Rte de Moutier 11, 2800 Delémont")],
 "Berne": [("Droguerie du Vallon","Rue Francillon 21, 2610 Saint-Imier"),("Droguerie Kropf GmbH","Chem. Geyisried 4, 2504 Bienne"),("Gstaaderhof Pharmacy","Lauenenstrasse 20, 3780 Gstaad"),("Pharmacie Jaggi","Dorfstrasse 54, 3792 Saanen"),("Naturdrogerie Bern","Giacomettistrasse 15, 3006 Berne"),("Dr. Noyer Pharmacie","Schauplatzgasse 7, 3011 Berne"),("Ayurveda & Yoga Lab","Rue de la Gare 38, 2502 Bienne"),("Düby AG","Marktgasse 23, 4900 Langenthal"),("Drogerie Renfer Beat","Bielstrasse 1, 2543 Lengnau"),("PharmaciePlus du Vallon","Rue Francillon 4, 2610 St-Imier")],
 "Valais": [("Droguerie Sierroise","Rue du Bourg 4, 3960 Sierre"),("Droguerie Beaulieu","Route de l'Hôpital 4, 3960 Sierre"),("PharmaciePlus Lauber","Avenue de la Gare 7, 1920 Martigny"),("PharmaciePlus Grand'Vigne","Rue du Bourg-Dernier 23, 1896 Vouvry"),("Pharma Crans","Grand Place 7, 3963 Crans-Montana"),("Droguerie Garrone","Av. de l'Industrie 8, 1870 Monthey"),("PharmaciePlus de Vétroz","Route Cantonale 90, 1963 Vétroz"),("PharmaciePlus Uvrier Centre","Route d'Italie 115, 1958 Uvrier"),("Pharmacie de l'Abbaye","Route de Verbier 11, 1934 Le Châble"),("Pharmacie von Roten Centre Migros","Chemin de Provence 4, 1926 Fully"),("Pharmacie Internationale Verbier","Place Centrale 4, 1936 Verbier"),("Pharmacie Gindre","Rue de Lausanne 49, 1950 Sion"),("Pharmacie Conthey Centre","Route Cantonale 18, 1964 Conthey"),("Pharmacie Centrale","Place Centrale 4, 1920 Martigny")],
 "Genève": [("PharmaciePlus de Grenus","Place de Grenus 12, 1201 Genève"),("Pharmacie Impériale","Rue de Coutance 7, 1201 Genève"),("Pharmacie Vergell","Rue Paul Bouchet 5, 1201 Genève"),("Pharmacie Bedat","Boulevard James-Fazy 7, 1201 Genève"),("PharmaciePlus du Rondeau","Rue Ancienne 84, 1227 Carouge"),("Pharmacie Bleue","Route de Thonon 60, 1222 Vésenaz"),("Pharmacie des Philosophes","Boulevard des Philosophes 16, 1205 Genève"),("Pharmacie de l'Hôpital","Rue Lombard 15, 1205 Genève"),("Faust Pharmacie","Rue de Vermont 14, 1202 Genève"),("Pharmacie de Bernex","Rue de Bernex 260, 1233 Bernex"),("Pharmacie Dolea","Rue Daubin 22, 1203 Genève"),("Pharmacie de Veyrier","Rte de Veyrier 255, 1255 Veyrier"),("Pharmacie du Chêne-Vert","Rue de Genève 94, 1226 Thônex"),("Pharmacie Plaza","Rue du Cendrier 21, 1201 Genève"),("Pharmacie de la Bâtie","Chem. du Repos 6, 1213 Petit-Lancy"),("Pharmacie de la Fontenette","Rue de la Fontenette 23, 1227 Carouge"),("Pharmacie des Alpes","Rue des Alpes 17, 1201 Genève"),("Pharmacie du Bourg-de-Four","Pl. du Bourg-de-Four 10/12, 1204 Genève"),("PharmaciePlus du Mortier d'Or","Rue de Coutance 12, 1201 Genève"),("Pharmacie de Miremont","Av. de Champel 59, 1206 Genève"),("Pharmacie Gouda","Av. Antoine-Marie Mirany 20, 1225 Chêne-Bourg"),("Pharmacie Eaux-Vives-Lac","Rue des Eaux-Vives 16, 1207 Genève"),("Pharmacie Internationale","Place des Alpes 2, 1201 Genève"),("Pharmacie de la Chapelle","Chemin de Compostelle 7, 1212 Grand-Lancy"),("Pharmacie de Villereuse","Rue de la Terrassière 32, 1207 Genève")],
 "Vaud": [("Droguerie de Villeneuve","Grand Rue 37, 1844 Villeneuve"),("Droguerie du Portail","Grand-Rue 64, 1530 Payerne"),("Pharmacie Holistique de la Riviera","Av. des Planches 22C, 1820 Montreux"),("Droguerie Herboristerie Sylvie Pollien","Rte Aloys-Fauquez 95, 1018 Lausanne"),("Pharmacie de la Clergère","Ch. du Pré-de-la-Tour 10, 1009 Pully"),("Sen'Sù SA – Agora intégrative","Rue Saint-Pierre 4, 1003 Lausanne"),("Pharmacie de Genolier","Rte de la Gare 5, 1272 Genolier"),("Pharmacie Droguerie d'Ollon","Place de l'Hôtel de Ville 2, 1867 Ollon"),("PharmaciePlus Fleury","Av. Centrale 123, 1884 Villars-sur-Ollon"),("Pharmacie Métro Ouchy","Place de la Navigation, 1006 Lausanne"),("Droguerie d'Aigle","Rue Farel 10, 1860 Aigle"),("PharmaciePlus du Marché","Grande Place 2, 1800 Vevey"),("PharmaciePlus du Flon","Voie du Chariot 6, 1003 Lausanne"),("PharmaciePlus de la Fauvette","Avenue de Chailly 6, 1012 Lausanne"),("PharmaciePlus Centrale Nyon","Rue de la Morâche 9, 1260 Nyon"),("Pharmacie Métro Flon","Pl. de l'Europe 5, 1003 Lausanne"),("Pharmacie Populaire de la Tour","Rue de l'Ale 40, 1003 Lausanne"),("Pharmacie de la Planchette","Chem. de la Planchette 3, 1860 Aigle"),("PharmaciePlus Plan-Soleil","Av. du Général-Guisan 24, 1800 Vevey"),("Pharmacie de Grandson","Rue Haute 2, 1422 Grandson"),("Pharmacie Pharm-Y-Parc","Av. des Découvertes 3, 1400 Yverdon-les-Bains")],
 "Neuchâtel": [("Pharmacie de la Gare","Place de la Gare 4, 2300 La Chaux-de-Fonds"),("Pharmacie Pillonel","Balancier 7, 2300 La Chaux-de-Fonds"),("PharmaciePlus Bourquin","Grand'Rue 11, 2108 Couvet"),("PharmaciePlus du Val-de-Travers","Près-de-la-Porte, 2108 Couvet"),("PharmaciePlus de l'Orangerie","Faubourg de l'Hôpital, 2000 Neuchâtel"),("PharmaciePlus de Colombier","Rue Haute 23a, 2013 Colombier"),("PharmaciePlus du Bourg Marin","Auguste-Bachelin 11, 2074 Marin-Epagnier"),("PharmaciePlus de la Rosière","Rue des Parcs 84, 2000 Neuchâtel"),("Pharmacie de la Gare","Place de la Gare 1, 2000 Neuchâtel"),("Droguerie Schneitter","Rue de l'Hôpital 19, 2000 Neuchâtel"),("Pharmacie de l'Ecluse","Rue de l'Ecluse 38, 2000 Neuchâtel"),("Pharmacie Centrale","Av. Léopold-Robert 47-49, 2300 La Chaux-de-Fonds")],
 "Fribourg": [("Droguerie Roggen-Le Brun","Grand-Rue 27, 1470 Estavayer-le-Lac"),("Pharmacie du Levant","Rte de Riaz 6, 1630 Bulle"),("Droguerie Moennat","Rue de Gruyères 22, 1630 Bulle"),("PharmaciePlus Repond","Rue de Gruyères 35, 1630 Bulle"),("Pharmacie de Chénens","Route du Pontet 19, 1744 Chénens"),("Pharmacie Champ de l'Orme","Route du Château-d'Affry 6, 1762 Givisiez"),("Pharmacie de Givisiez","Route Jo-Siffert 4, 1762 Givisiez"),("Pharmacie-Droguerie MarlyMed","Rte du Midi 12A, 1723 Marly"),("PharmaciePlus du Bourg","Pl. de l'Hôtel de Ville 1, 1700 Fribourg")],
 "Tessin": [("Farmacia Rossetti","Contrada dei Rossetti 8, 6710 Biasca"),("Farmacia 5 Vie","Piazza Cinque Vie 5, 6932 Breganzona"),("Farmacia Sant'Antonio","Contrada Busi 3, 6816 Bissone"),("PharmaciePlus Malè","Piazza Indipendenza 4, 6500 Bellinzona"),("Farmacia Elvetica","Piazza Stazione 4, 6600 Muralto"),("PharmaciePlus Centro","Via Mezzana 31A, 6616 Losone"),("PharmaciePlus delle Semine","Via Tommaso Rodari 3, 6500 Bellinzona")],
 "Zurich": [("Droguerie Pieren","Forchstrasse 143, 8132 Egg"),("Zum Grünen Hof","Seestrasse 2, 8330 Pfäffikon"),("Droguerie Schnellmann","Gotthardstrasse 37, 8800 Thalwil"),("Droguerie Roth","Dorfstrasse 84, 8706 Meilen"),("Droguerie Rusconi Star&Smile","Bauelenzelgstrasse 10, 8194 Hüntwangen"),("Centrum Drogerie AG","Kappenbühlweg 5, 8049 Zurich"),("BioHuus GmbH","Alte Landstrasse 92, 8702 Zollikon"),("Droguerie Süess","Zugerstrasse 58, 8820 Wädenswil"),("Drogerie Teufer AG","Turmstrasse 17, 8330 Pfäffikon")],
 "Bâle, Soleure, Lucerne, Thurgovie": [("Rosen Apotheke","Rudolfstrasse 4, 4054 Bâle"),("Breite-Apotheke AG","Zürcherstrasse 97, 4052 Bâle"),("Natürlich Berger","Hauptstrasse 49, 4450 Sissach"),("Droguerie Nagel","Hauptgasse 9, 4500 Soleure"),("Hildegard Drogerie","Marktplatz 14, 2540 Granges"),("Naturdrogerie Frey","Luzernerstrasse 26, 6010 Kriens"),("Drogerie-Parfümerie Fischer","Hauptstrasse 79, 8274 Tägerwilen")],
}
