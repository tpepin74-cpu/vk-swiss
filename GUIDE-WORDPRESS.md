# VK Swiss — Reconstruction WordPress / Elementor Pro (site vitrine, sans e-commerce)

Maquette de référence : ce dépôt (`python3 build/build.py`). Version 2 : site vitrine, laboratoire suisse vert, storytelling 3D au scroll, zéro allégation de santé.

## 1. Socle
- WordPress + thème léger (Hello Elementor) + **Elementor Pro**. **Pas de WooCommerce** : aucun panier, prix ni paiement.
- Polices : Manrope (titres et textes), JetBrains Mono (étiquettes « laboratoire »), hébergées localement (nLPD).
- Couleurs : vert laboratoire `#0b1f17` / `#0f5b3f` / `#1f8a5c`, menthe `#d9efe3`, papier `#f6f9f6`, or ghee `#d9a531`. Le rouge VK est réservé à la croix suisse.
- Préproduction en `noindex` (Réglages > Lecture), à retirer seulement à la mise en ligne.

## 2. Pages
Accueil · La collection · 6 pages « univers » produit · La Maison · Ayurvéda & ghee · Où trouver VK Swiss · FAQ · Contact · **Informations réglementaires** · Mentions légales · Confidentialité.
Supprimées par rapport à la V1 : boutique, panier, CGV, livraison & retours.

## 3. Storytelling au scroll (« univers »)
Chaque page clé ouvre sur une section `.story` collante (hauteur 500–600 svh) :
1. **Séquence image par image** (Runway, 72 images WebP) : `assets/story/<univers>/d/` (desktop 16:9) et `m/` (mobile 9:16), plus un `poster.jpg`. Le défilement pilote l'image affichée sur un `<canvas>`.
2. **Plan laboratoire** (photo ultra-réaliste, modèle d'image OpenAI via Runway) : `assets/lab/*.jpg`, fondu et zoom lent selon la progression.
3. **Coffret 3D Blender** (Cycles, fond transparent) : `assets/3d/<produit>/000…webp` et `final.webp`. Le coffret pivote et le blister glisse hors de l'étui au scroll. Script source : `blender/box.py`.
4. Particules d'ambiance (neige, poussière d'or, bokeh, étoiles, pétales) propres à chaque univers.
5. Chapitres de texte (4 par page) qui apparaissent puis disparaissent.

**Intégration Elementor** : un widget HTML contenant le bloc `.story` (copié depuis la maquette) + `assets/js/app.js` (moteur `Story`) chargé en pied de page. Médias dans `/wp-content/uploads/vk-story/`. Respect de `prefers-reduced-motion` : les chapitres s'affichent en simple texte, sans animation.

## 4. Formulaire de contact (Elementor Pro)
Widget « Formulaire », nom « Demande VK Swiss ». Champs : `nom`, `email`, `telephone`, `sujet` (liste), `message`, `rappel`, `consentement`.
Actions après envoi : **Collecter les soumissions** (Elementor > Envois), **E-mail** (info@vk-swiss.ch), **E-mail 2** (accusé de réception). Les paramètres `?sujet=` et `?msg=` pré-remplissent le formulaire (conseiller, revendeurs).

## 5. Conseiller VK (chatbot local)
`assets/js/app.js` + `assets/js/data.js` (généré depuis `build/kb.py`) : recherche TF-IDF sur les contenus du site, 100 % dans le navigateur. **Règle de conformité intégrée** : toute question qui associe une plante à un symptôme, un besoin ou un effet (stress, sommeil, énergie, libido, digestion, poids…) reçoit une réponse de renvoi vers le médecin ou le pharmacien, jamais une recommandation de produit. Toujours un appel à l'action « Appeler » / « Écrire ».

## 6. Mobile « application »
Barre d'onglets flottante (Accueil, Collection, Conseil, Trouver, Menu), menu en feuille glissante (bottom sheet), en-tête translucide, transitions de page (View Transitions), manifeste PWA + service worker, zones sûres iOS, bouton « Trouver » collant sur les fiches.

## 7. SEO / GEO
Données structurées Organization, WebSite, Product (sans offre ni prix), BreadcrumbList, FAQPage, Article, ItemList (pharmacies), VideoObject. `llms.txt`, `sitemap.xml`, canoniques, Open Graph. Rank Math ou Yoast pour reprendre les métadonnées.

## 8. Conformité réglementaire : checklist avant mise en ligne
**Principe retenu : aucune allégation de santé, dans aucun pays.**
- Suisse : seules les allégations de l'annexe 14 OIDAl (ou autorisées par l'OSAV) sont admises (art. 31 OIDAl). Aucune ne concerne ces plantes. Les mentions de bien-être général ne sont admises qu'accompagnées d'une allégation autorisée (art. 34 OIDAl). Les allégations thérapeutiques sont interdites. Le droit suisse ne reprend pas le régime UE des allégations « en attente » pour les plantes.
- UE / France : règlement (CE) 1924/2006 (liste positive), règlement 1169/2011, directive 2002/46, décret 2006-352, arrêté plantes du 24 juin 2014. Déclaration préalable des compléments en France (Téléicare) avant toute vente en France.
- **À ne jamais écrire** (site, réseaux, film, packaging) : sérénité, anti-stress, énergie, vitalité, concentration, mémoire, libido, masculin/féminin comme bénéfice, hormones, immunité, digestion, articulations, sommeil, adaptogène, détox, « booste », « favorise », « contribue à », « absorption / biodisponibilité améliorée par le ghee », « approuvé FDA », chiffres d'efficacité, témoignages d'effet.
- **Autorisé** : nom de la plante, partie utilisée, origine, histoire et place culturelle dans l'ayurvéda (sans effet), composition, standardisation des extraits, procédé du ghee, origine suisse (si justifiée), précautions.
- **Mentions obligatoires** (site et étiquette) : « complément alimentaire », nom des plantes et substances, dose journalière recommandée, « ne pas dépasser la dose journalière recommandée », « ne remplace pas un régime alimentaire varié et équilibré et un mode de vie sain », « tenir hors de portée des jeunes enfants », allergènes en évidence (**lait** : ghee ; **poisson** : gélatine), quantité nette, lot et DDM, responsable de la mise sur le marché.
- **Ashwagandha** : avis ANSES d'avril 2024 (déconseillé aux femmes enceintes ou allaitantes et en cas de troubles thyroïdiens ou cardiaques) ; interdite au Danemark. Recommandation : aligner l'étiquette (actuellement « avant 16 ans ») sur un âge minimal de 18 ans et ajouter les troubles thyroïdiens, hépatiques et cardiaques.
- **Shilajit (mumijo)** : catalogue Novel Food UE, admis uniquement en complément alimentaire. Vérifier le statut pays par pays.
- **Swissness** (croix suisse, « fabriqué en Suisse », « ghee suisse ») : 80 % du poids des matières premières disponibles en Suisse (100 % pour le lait) et étape de transformation essentielle en Suisse (OIPSD). Plantes non disponibles en Suisse exclues du calcul. Conserver le justificatif.
- Points de vente hors de Suisse (France, Monaco, Italie, Luxembourg, Belgique cités sur l'ancien site) : retirés tant que l'étiquetage local n'est pas validé.
- Faire valider le site, le film et le packaging par un juriste en droit alimentaire ou le chimiste cantonal (JU) avant publication.
- Pages légales à compléter : IDE/UID, responsable de publication, hébergeur, sous-traitants et durées de conservation (nLPD).

## 9. Crédits médias
- Séquences vidéo et photos de laboratoire : Runway (Seedance 2.5, GPT Image 2.6).
- Coffrets 3D : Blender 5 / Cycles (texture issue des packshots officiels).
- Film 55 s : Runway (voix française, 3 musiques), montage ffmpeg.
